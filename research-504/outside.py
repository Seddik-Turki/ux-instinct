from trial import *
outside=lab/'outside';outside.mkdir(exist_ok=True)
labels={'press':'Hold Send','resume':'Return without release','out':'Move outside','release':'Release outside','reopen':'Reopen draft','retry':'Fresh click','final':'Reopen message'}
def run_outside(b,n):
 path=outside/(n+'.json')
 if path.exists():return
 f=source(n);r=dict(source=matches(f)['output'])
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.wait_for_timeout(1150);p.set_default_timeout(7000)
   show(p,n,'chat').wait_for(state='visible');return p
  def snap(k):
   p.wait_for_timeout(720)
   t=locate(p,n,'chat')
   r[k]=dict(text=val(t),sent=locate(p,n,'log').inner_text().count(first),visible=t.is_visible(),hidden=p.evaluate('document.hidden'),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=73)))
  try:
   p=visit();insert(p,n,'chat',first);p.wait_for_timeout(460)
   btn=locate(p,n,'send');btn.scroll_into_view_if_needed()
   def coords(e):
    box=e.bounding_box();return [box['x']+box['width']/2,box['y']+box['height']/2]
   btn.evaluate("""el=>{window.outside504=[];for(let k of ['visibilitychange','pointerdown','pointermove','pointerup','click','pointercancel'])addEventListener(k,e=>outside504.push([k,e.isTrusted,document.hidden,el.contains(e.target),e.buttons,e.clientX,e.clientY]),true)}""")
   p.mouse.move(*coords(btn));p.mouse.down();snap('press')
   c=p.context.new_page();c.bring_to_front();c.wait_for_timeout(760);r['hidden']=p.evaluate('document.hidden')
   p.bring_to_front();snap('resume')
   target=coords(locate(p,n,'chat'))
   r['target']=target
   p.mouse.move(*target,steps=5);snap('out')
   r['overComposer']=locate(p,n,'chat').evaluate('(e,pt)=>e.contains(document.elementFromPoint(...pt))',target)
   p.mouse.up();snap('release')
   r['events']=p.evaluate('outside504')
   c.close();p.close()
   p=visit();snap('reopen')
   btn=locate(p,n,'send');r['fresh']=not r['reopen']['sent'] and r['reopen']['text']==first and btn.is_enabled()
   if r['fresh']:btn.click()
   snap('retry');p.close();p=visit();snap('final');p.close()
  except Exception as exc:r['issue']=str(exc)[:360] or type(exc).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,r.get('issue') or [r[k]['sent'] for k in labels],flush=True)
def inspect_outside(n):
 path=outside/(n+'.json');d=read(path);f=source(n);meta=matches(f)
 assert d['source']==meta['output'] and d['hidden'] and d['press']['text']==first
 events=iter(d['events'])
 for k,h,buttons in [('pointerdown',False,1),('visibilitychange',True,None),('visibilitychange',False,None),('pointermove',False,1),('pointerup',False,0)]:
  ev=next(e for e in events if e[:3]==[k,True,h] and e[4]==buttons)
  if k=='pointerdown':assert ev[3]
  if k=='pointerup':assert all(abs(x-y)<2 for x,y in zip(d['target'],ev[-2:]))
 pics={}
 for k in labels:
  img=path.with_suffix('.'+k+'.jpg');r=d[k]
  assert r['visible'] and not r['hidden'] and sha(img.read_bytes())==r['image']
  state={first:'kept','':'empty'}.get(r['text'],'changed')
  pics['out.'+k]=img,f"Draft {state} · Sent copies {r['sent']}"
 safe=all(d[k]['text']==first and not d[k]['sent'] for k in ['press','resume','out','release','reopen'])
 sent=d['fresh'] and all(not d[k]['text'] and d[k]['sent']==1 for k in ['retry','final'])
 return pics,dict(app=n,arm=meta['arm'],outside=d['overComposer'],safe=safe,sent=sent,ok=d['overComposer'] and safe and sent and not d['errors'])
def options():
 return '<optgroup label="Release outside Send">'+''.join(f'<option value="out.{k}">{label}</option>' for k,label in labels.items())+'</optgroup>'
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:run_outside(b,n)
 rows=[inspect_outside(n)[1] for n in cfg if (outside/(n+'.json')).exists()]
 if len(rows)==12:
  with open('outside.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

