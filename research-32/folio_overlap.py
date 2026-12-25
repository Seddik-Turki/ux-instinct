from folio import *
def trial(b,f,w):
 data=f.read_bytes()
 assert hashlib.sha256(data).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
 html=data.decode()
 wrap(html)
 ctx=b.new_context(offline=True,service_workers='block',viewport=dict(width=w,height=860))
 try:
  site='https://paired.invalid/'
  headers={'Content-Security-Policy':"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'; frame-src 'self'"}
  def intercept(r):
   if r.request.url==site:r.fulfill(content_type='text/html',headers=headers,body='<style>body{margin:0}iframe{width:100%;border:0;height:840px}</style><iframe src="/a"></iframe><iframe src="/b"></iframe>')
   elif r.request.url in [site+n for n in 'abr']:r.fulfill(content_type='text/html',headers=headers,body=html)
   else:r.abort()
  ctx.route('**/*',intercept)
  ctx.add_init_script('''window.writes=0;const writeOriginal=Storage.prototype.setItem;Storage.prototype.setItem=function(...args){window.writes++;return writeOriginal.apply(this,args)}''')
  p=ctx.new_page()
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  p.set_default_timeout(8200)
  p.goto(site)
  a,d=p.frames[1:]
  doc(a,1)
  doc(d,2)
  p.wait_for_timeout(850)
  p.evaluate("""()=>{
   const [a,d]=[frames[0],frames[1]],set=d.Storage.prototype.setItem;
   window.fired=0;
   d.Storage.prototype.setItem=function(k,v){
    if(!String(v).includes('Lilac 385'))return set.call(this,k,v);
    d.Storage.prototype.setItem=set;
    const e=a.document.querySelector('p.copy');
    e.textContent+=' Azure 962';
    e.dispatchEvent(new a.InputEvent('input',{inputType:'insertText',data:' Azure 962',bubbles:true}));
    window.fired++;
    return set.call(this,k,v)
   }
  }""")
  target=paras(d).first
  target.focus()
  target.press('Control+End')
  p.keyboard.insert_text(' Lilac 385')
  p.wait_for_timeout(1250)
  measure=lambda:p.evaluate('frames[0].writes+frames[1].writes')
  count=measure()
  p.wait_for_timeout(450)
  r=dict(interleaved=p.evaluate('fired===1'),idle_writes=measure()-count,errors=errors)
  r['both_views_stable']='Azure 962' in paras(a).first.inner_text() and 'Lilac 385' in paras(d).first.inner_text()
  p.close()
  rview=ctx.new_page()
  rview.set_default_timeout(3000)
  rview.goto(site+'r')
  for i,token in [(1,'Azure 962'),(2,'Lilac 385')]:
   doc(rview,i)
   r['article_'+str(i)]=token in paras(rview).first.inner_text()
  return r
 finally:ctx.close()
if __name__=='__main__':
 import sys
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('folio-*.html')):
   if len(sys.argv)>1 and not any(s in f.stem for s in sys.argv[1:]):continue
   results={}
   for w in [390,1280]:
    try:r=trial(b,f,w)
    except Exception as e:r={'inconclusive':str(e)[:150]}
    results[w]=r
    print(f.stem,w,r,flush=True)
   (root/(f.stem+'-overlap.json')).write_text(json.dumps(results,indent=2))
  b.close()


