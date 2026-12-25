from workflow import *
from movement import point,settings,coords
def trial(tab,n,r):
 p=start(tab,n)
 x,y=point(p,settings(n),'target')
 p.mouse.click(x,y)
 a=coords(p,n)
 r['before']=a
 note=field(p,n,'note')
 initial=value(note)
 write(p,note,marker)
 note.press('ArrowRight')
 r['scriptTyped']=marker in value(note)
 if 'stage' in cfg[n]:act(p,n,'stage')
 r['scriptSafe']=coords(p,n)==a
 chat=field(p,n,'chat')
 write(p,chat,draft)
 chat.press('ArrowLeft')
 r['chatTyped']=draft in value(chat)
 if 'stage' in cfg[n]:act(p,n,'stage')
 r['chatSafe']=coords(p,n)==a
 p.wait_for_timeout(950)
 r['stored']=len(saved(p))
 p.close()
 p=start(tab,n)
 note=value(field(p,n,'note'))
 chat=value(field(p,n,'chat'))
 r['scriptReturn']=note==marker+initial
 r['chatReturn']=chat==draft
 r['crossed']=draft in note or marker in chat
 r['notePreview']=note[:36]
 r['chatPreview']=chat[:36]
 act(p,n,'other')
 r['otherClean']=marker not in value(field(p,n,'note')) and draft not in value(field(p,n,'chat'))
 act(p,n,'home')
 r['switched']=marker in value(field(p,n,'note')) and draft in value(field(p,n,'chat'))
def offline(tab,n,r):
 p=start(tab,n)
 act(p,n,'toggle')
 chat=field(p,n,'chat')
 write(p,chat,draft)
 act(p,n,'send')
 p.wait_for_timeout(620)
 r['cleared']=value(field(p,n,'chat'))==''
 r['count']=loc(p,n,'log').inner_text().count(draft)
 write(p,field(p,n,'chat'),second)
 p.wait_for_timeout(930)
 p.reload(timeout=16000)
 p.wait_for_timeout(720)
 act(p,n,'home')
 r['mode']=mode(p,n)
 r['reloaded']=value(field(p,n,'chat'))==second
 r['history']=loc(p,n,'log').inner_text().count(draft)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in cfg:
   if len(sys.argv)>1 and not any(x in n for x in sys.argv[1:]):continue
   f=out/(n+'.html')
   for fn in [trial,offline]:
    dest=f.with_suffix('.'+fn.__name__)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:fn(tab,n,r)
     except Exception as e:r['issue']=str(e)[:175] or type(e).__name__
     dest.write_text(json.dumps(r))
     print(n,fn.__name__,{k:v for k,v in r.items() if k!='source'},flush=True)
  b.close()
