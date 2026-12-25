from repair import *
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  for mode in ['repeat','failed']:
   with application(b,fixed,w) as (tab,errors):
    p=start(tab,name)
    act(p,name,'toggle')
    t=field(p,name,'chat')
    def count():
     return loc(p,name,'log').inner_text().count(draft)
    if mode=='failed':
     p.evaluate("""()=>{const original=Storage.prototype.setItem;window.rejectStorage=true;Storage.prototype.setItem=function(key,value){
       if(window.rejectStorage&&key.includes('queue:'))throw new DOMException('Insufficient storage','QuotaExceededError');
       return original.call(this,key,value)}}""")
    write(p,t,draft)
    act(p,name,'send')
    if mode=='failed':
     assert value(t)==draft and count()==0
     p.evaluate('window.rejectStorage=false')
     act(p,name,'send')
    assert value(t)=='' and count()==1
    want=1
    if mode=='repeat':
     p.keyboard.insert_text(draft)
     p.wait_for_timeout(530)
     act(p,name,'send')
     want=2
     assert value(t)=='' and count()==2
    p.keyboard.insert_text(second)
    p.wait_for_timeout(640)
    for i in range(3):
     act(p,name,'toggle')
     p.wait_for_timeout(480)
     assert count()==want and value(t)==second
    p.reload(timeout=16000)
    p.wait_for_timeout(970)
    act(p,name,'home')
    assert value(field(p,name,'chat'))==second and count()==want and not errors
    rows.append(dict(width=w,mode=mode,count=count(),draft=True))
    print(rows[-1],flush=True)
    Path('repeat.json').write_text(json.dumps(rows))
 b.close()
