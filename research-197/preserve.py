from revisit import *
assert old
lab=base/'lab'
lab.mkdir(exist_ok=True)
name='show2-sol-nudge'
f=out/(name+'.html')
meta=matches(f)
s=get(f)
def patch(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
patch('      function mount(field) {',"""      const held=new Map();
      function mount(field) {
        const key=chapter().id+':'+field;
        if(held.has(key)){
          const cached=held.get(key);
          held.delete(key);
          panels[field]=cached;
          cached.element.hidden=false;
          cached.element.style.display='';
          sync(field);
          return;
        }""")
patch("$(field + '-host').replaceChildren(element);","$(field + '-host').append(element);")
patch("        panel.element.remove();","""        panel.element.hidden=true;
        panel.element.style.display='none';
        held.set(chapter().id+':'+field,panel);""")
p=lab/'held.html'
p.write_bytes(s.encode())
p.with_suffix('.json').write_text(json.dumps(dict(output=sha(p.read_bytes()),source=meta['output'],label='Separate diagnostic copy, retains inactive chapters in DOM')))
exec(get(root/'handoff.py').split('with sync_playwright()')[0])
exec(get(root/'departure.py').split('with sync_playwright()')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for key in ['return','primary','recovery']:
  for mode in (modes if key!='recovery' else ['handoff','departure']):
   for repeat in range(2):
    dst=lab/(key+'-'+mode+str(repeat)+'.json')
    if dst.exists():continue
    with application(b,p,1280) as (tab,errors):
     r=dict(errors=errors,source=sha(p.read_bytes()))
     try:
      if key=='primary':run(tab,name,r,mode)
      elif key=='return':examine(tab,name,r,mode)
      elif mode=='handoff':run_trial(tab,name,r)
      else:departure(tab,name,r)
     except Exception as e:r['issue']=repr(e)[:150]
     dst.write_text(json.dumps(r))
     print(key,mode,repeat,r.get('pass'),r.get('issue'),flush=True)
 b.close()
