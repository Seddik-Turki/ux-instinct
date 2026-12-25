from test import *
exec(Path('labels.py').read_text().split('def run(tab')[0])
probe=probe.replace('text:String(text),frame,rect:', 'text:String(text),frame,v:v.map(p=>[p.x,p.y]),rect:').replace('return {count:recent.length','return {glyphs:recent,count:recent.length')
def separate(a,b):
 for poly in [a,b]:
  for p,q in [(poly[0],poly[1]),(poly[1],poly[2])]:
   dx=q[0]-p[0];dy=q[1]-p[1]
   axis=lambda x:[dx*u[1]-dy*u[0] for u in x]
   A,B=axis(a),axis(b)
   if max(A)<=min(B) or max(B)<=min(A):return True
 return False
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in out.glob('*.html'):
  if not f.with_suffix('.labels1280').exists():continue
  for w in [320,390,768,1280]:
   k=read(f.with_suffix('.labels'+str(w)))
   if not any(k.get(x,{}).get('pairs') for x in ['initial','selected','moved']):continue
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.add_init_script(probe)
    p.reload(timeout=18000)
    p.wait_for_timeout(1030)
    for step in ['initial','selected','moved']:
     if step=='selected':p.mouse.click(*k['point'][:2])
     if step=='moved':
      for _ in range(6):p.keyboard.press('ArrowRight')
     p.wait_for_timeout(430)
     d=p.evaluate('currentLabels()')
     assert d['pairs']==k[step]['pairs'],(f,w,step)
     for i,j in d['pairs']:
      a,z=[next(t['v'] for t in d['glyphs'] if t['text']==s) for s in (i,j)]
      rows.append(dict(file=f.name,width=w,step=step,a=a,b=z,separate=separate(a,z)))
    assert not errors
 b.close()
print(len(rows),sum(r['separate'] for r in rows))
Path('oriented.json').write_text(json.dumps(rows,indent=2))
