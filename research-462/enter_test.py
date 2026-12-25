from check import *
folder=root/'enter';folder.mkdir(exist_ok=True)
titles={'first':'Type a message','enter':'Press Enter','next':'Type another message','shift':'Press Shift+Enter','more':'Continue typing','reopen':'Close and reopen'}
markers=['Focus 16','Gobo 27','Lens 38']
def run_case(b,n):
 path=folder/(n+'.json');f=out/(n+'.html')
 if path.exists():return
 r=dict(source=matches(f)['output'])
 with application(b,f,1280) as (tab,errors):
  def visit():
   p=tab();p.bring_to_front();p.set_default_timeout(5500);p.wait_for_timeout(830)
   show(p,n,'chat').wait_for(state='visible');return p
  def snap(k):
   p.wait_for_timeout(560)
   t=locate(p,n,'chat')
   log=locate(p,n,'log')
   thread=log.inner_text() if log.count() else ''
   r[k]=dict(text=val(t),counts=[thread.count(m) for m in markers],active=t.evaluate('e=>document.activeElement===e'),tag=t.evaluate('e=>e.tagName'),disabled=locate(p,n,'send').is_disabled(),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=77)))
  try:
   p=visit();insert(p,n,'chat',markers[0]);snap('first');p.keyboard.press('Enter');snap('enter')
   t=show(p,n,'chat');t.click();t.press('Control+a');p.keyboard.insert_text(markers[1]);snap('next')
   p.keyboard.press('Shift+Enter');snap('shift');p.keyboard.insert_text(markers[2]);snap('more')
   p.close();p=visit();snap('reopen');r['errors']=errors
   assert not errors,errors
  except Exception as e:r['issue']=str(e)[:380] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,r.get('issue') or [(r[k]['text'],r[k]['counts']) for k in titles],flush=True)
def options():
 return '<optgroup label="Chat · Enter and Shift+Enter">'+''.join(f'<option value="chatkey.{k}">{v}</option>' for k,v in titles.items())+'</optgroup>'
def load(f):
 path=folder/(f.stem+'.json');r=trace462(path)
 assert r['source']==matches(f)['output'] and reviewed462(r)
 assert r['first']['text']==markers[0] and r['next']['text']==markers[1]
 return r,path
def assess(f):
 r,path=load(f);v=r['enter']
 return dict(buttonEnabled=not r['first']['disabled'],enterSent=v['counts']==[1,0,0] and not v['text'],enterFocus=v['active'],enterLine='\n' in v['text'],multiline=r['next']['tag']=='TEXTAREA',shiftLine=r['more']['text']=='\n'.join(markers[1:]),shiftSent=r['shift']['counts'][1]>0,enterStored=r['reopen']['counts']==[1,0,0])
def pair(f,broken):
 r,path=load(f);res={}
 for k in titles:
  v=r[k];pic=path.with_suffix('.'+k+'.jpg')
  assert v['image']==sha(pic.read_bytes())
  text=v['text'].replace('\n',' ↵ ') or 'empty'
  res['chatkey.'+k]=pic,f'Draft · {text} | Sent ×{sum(v["counts"])} | Send '+('disabled' if v['disabled'] else 'enabled')
 return res
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:run_case(b,n)
