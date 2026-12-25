from trial import *
from browser import sync_playwright,pagecode
P('quote').mkdir(exist_ok=True)
ids={'Accord':('M038','M011','northern entrance','compensation'),'Strata':('M061','M019','pale band','interpretation'),'Cadence':('M049','M007','final chord','harmony')}
def run_quote(b,j):
 uid=j['id'];app=j['app'];origin,target,phrase,room=ids[app]
 c=b.new_context(viewport=dict(width=1280,height=800),service_workers='block')
 url='http://127.0.0.1:9812/'
 c.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html; charset=utf-8',body=pagecode(uid,False)) if r.request.url.split('?')[0]==url else r.abort())
 p=c.new_page()
 p.set_default_timeout(2200);p.set_default_navigation_timeout(12000)
 p.on('dialog',lambda d:d.dismiss())
 def visit():
  p.goto(url);p.wait_for_timeout(220)
  def content():return p.locator('body').inner_text()
  if origin not in content():
   btn=p.get_by_role('button',name=re.compile(room,re.I))
   if btn.count():btn.first.click()
   else:
    for o in p.locator('select option').all():
     if room in o.inner_text().lower():o.locator('..').select_option(value=o.evaluate('e=>e.value'));break
   p.wait_for_timeout(200)
  if origin not in content():return dict(signal=None,proof='Could not locate '+origin+' in the active conversation')
  link=p.locator('button:visible,a:visible,[role=button]:visible,blockquote:visible,.quote:visible').filter(has_text=re.compile(target+'|'+phrase,re.I))
  if not link.count():return dict(signal=False,proof='No matching quote link among visible buttons, links and quote blocks')
  def score(el):
   v=el.inner_text()
   m=re.search(r'M[0-9]{3}',v)
   return (m is not None and m[0]==target,phrase in v.lower(),-len(v))
  action=max(link.all(),key=score)
  caption=action.inner_text()
  if len(caption)>320:return dict(signal=None,proof='Ambiguous target: '+caption[:100])
  def visible(key,exclude):
   return p.evaluate("""([key,exclude])=>{
    const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
    while(w.nextNode()){let n=w.currentNode;if(!n.nodeValue.includes(key))continue
     let el=n.parentElement;if(el.closest('script,style,select,option,blockquote,.quote,[data-jump]'))continue
     let row=el.closest('article,li,.msg,.message,[data-id]')||el;
     if(row.innerText.includes(exclude))continue
     let r=document.createRange();r.selectNodeContents(n);let rect=r.getBoundingClientRect()
     if(rect.width>0&&rect.height>0&&row.contains(document.elementFromPoint(rect.left+2,rect.top+rect.height/2)))return Math.round(rect.top);
    }return null}""",[key,exclude])
  action.scroll_into_view_if_needed();action.click();p.wait_for_timeout(680)
  pos=visible(target,origin)
  back=p.get_by_role('button',name=re.compile('back|return|resume|origin',re.I))
  if not back.count():return dict(signal=False,proof=[caption,pos,'No return button found'])
  control=back.first.inner_text();back.first.click();p.wait_for_timeout(690)
  after=visible(origin,'___')
  return dict(signal=pos!=None and after!=None,proof=[caption,pos,control,after])
 try:r=visit()
 except Exception as e:r=dict(signal=None,proof=str(e)[:200])
 finally:c.close()
 write('quote/'+uid+'.json',r);print(uid,r['signal'],flush=True)
if __name__=='__main__':
 verify()
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for j in jobs():
   u=j['id']
   if j['app'] in ids and P('runs',u+'.json').exists() and (not P('quote',u+'.json').exists() or u in sys.argv):run_quote(b,j)
  b.close()
