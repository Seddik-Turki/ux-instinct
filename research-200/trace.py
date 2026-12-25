from workflow import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for name in ['show2-astra-control','show1-sol-control']:
  f=out/(name+'.html')
  with application(b,f,1280) as (tab,errors):
   a=tab()
   a.wait_for_timeout(760)
   interact(a,'home',name)
   c=tab()
   c.wait_for_timeout(760)
   interact(c,'home',name)
   def record(label):
    a.wait_for_timeout(560)
    state=a.evaluate("([n,m])=>Object.values(localStorage).map(x=>[x.includes(n),x.includes(m)])",[marker,draft])
    rows.append(dict(name=name,stage=label,description=any(x[0] for x in state),chat=any(x[1] for x in state)))
   a.bring_to_front()
   write(a,edit(a,name),marker)
   record('Type description')
   c.bring_to_front()
   write(c,fields(c,name)[1],draft)
   record('Type chat')
   a.bring_to_front()
   record('Focus editor')
   interact(a,'save',name)
   record('Save description')
   c.close()
   record('Close chat')
   assert not errors
 b.close()
 Path('writes.json').write_text(json.dumps(rows,indent=2))
 for d in rows:print(*d.values())
