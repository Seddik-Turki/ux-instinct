from workflow import *
def test(tab,n,r):
 p=tab();p.wait_for_timeout(640)
 def text(k):
  t=field(p,n,k)
  t.click()
  return t
 def pair():return [value(text(k)) for k in ['note','chat']]
 def enter(send=False):
  if 'send' in cfg[n]:act(p,n,'send')
  else:p.keyboard.press('Enter')
  p.wait_for_timeout(480)
 def snap(tag):
  p.screenshot(path=out/(n+'.'+tag+'.jpg'),quality=78)
 def reload():
  p.reload(timeout=16000);p.wait_for_timeout(760)
 initial=r['initial']=pair()
 for k,v in [('note','Yew 142 '),('chat','Elm 246')]:write(p,text(k),v)
 full=r['full']=['Yew 142 '+initial[0],'Elm 246'+initial[1]]
 r['observed']=pair()
 r['retainedOnSwitch']=r['observed']==full
 snap('written')
 for step,key in [('back','Control+z'),('forward','Control+Shift+z')]:
  text('note');p.keyboard.press(key);p.wait_for_timeout(310)
  r[step]=pair()
  snap(step)
 r['isolated']=r['back']==[initial[0],full[1]]
 r['roundtrip']=r['retainedOnSwitch'] and r['isolated'] and r['forward']==full
 r['otherChanged']=r['back'][1]!=full[1]
 p.wait_for_timeout(950)
 reload()
 after=r['after']=pair()
 r['script']=after[0]==full[0]
 r['draft']=after[1]==full[1]
 if not after[1]:write(p,text('chat'),'Elm 246')
 enter()
 r['cleared']=value(text('chat'))==''
 r['once']=loc(p,n,'log').inner_text().count('Elm 246')==1
 p.keyboard.press('Control+z');p.wait_for_timeout(350)
 r['retired']=value(text('chat'))==''
 snap('sent')
 reload()
 r['remembered']=value(text('chat'))=='' and loc(p,n,'log').inner_text().count('Elm 246')==1
def recovery(tab,n,r):
 p=tab();p.wait_for_timeout(640)
 note=field(p,n,'note')
 original=value(note)
 write(p,note,'Ash 279 ')
 write(p,field(p,n,'chat'),'Birch 727')
 p.wait_for_timeout(1010)
 p.close()
 p=tab();p.wait_for_timeout(610)
 r['doc']=value(field(p,n,'note'))=='Ash 279 '+original
 r['draft']=value(field(p,n,'chat'))=='Birch 727'
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in cfg:
   if len(sys.argv)>1 and not any(a in n for a in sys.argv[1:]):continue
   f=out/(n+'.html')
   for fn in [test,recovery]:
    dest=f.with_suffix('.'+fn.__name__)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:fn(tab,n,r)
     except Exception as e:r['issue']=str(e)[:180] or type(e).__name__
     dest.write_text(json.dumps(r))
     print(n,fn.__name__,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors']},flush=True)
  b.close()
