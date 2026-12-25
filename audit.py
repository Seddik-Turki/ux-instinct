"""Secondary observations. Never update frozen grades. Run after generation or with --watch."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from bench.dashboard import HTML,API
import time,sys,json
def probe(b,js,mode):
 ctx=b.new_context(service_workers='block')
 p=ctx.new_page();p.set_default_timeout(2200)
 out={'dialogs':[]}
 def dialog(d):
  out['dialogs'].append(d.message[:140]);d.dismiss()
 p.on('dialog',dialog)
 ctx.route('**/*',lambda r:r.fulfill(content_type='text/html',body=HTML+'<script>'+API+'</script><script>'+js+'</script>') if r.request.resource_type=='document' and r.request.url.startswith('https://local.test/') else r.abort())
 try:
  p.goto('https://local.test/')
  p.click('[data-open="1"]');p.fill('#note','one')
  if mode=='reject':
   p.evaluate("window.mode='reject'");p.click('#save');p.wait_for_timeout(450)
   out.update(text=p.inner_text('#detail')[:500],retained=p.input_value('#note')=='one',enabled=p.is_enabled('#save'),writes=p.evaluate('writes.length'),status=p.inner_text('#status')[:180])
  else:
   p.click('#back');p.wait_for_timeout(280)
   out.update(stayed=p.is_visible('#detail'),value=p.input_value('#note'),active=p.evaluate('document.activeElement.id'))
 except Exception as e:out['error']=str(e)[:120]
 finally:ctx.close()
 return out
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  dest=Path('audit');dest.mkdir(exist_ok=True)
  while True:
   inputs=list(Path('results/dashboard').glob('*.js'))
   for f in sorted(inputs):
    target=dest/(f.stem+'.json')
    if target.exists():continue
    target.write_text(json.dumps({k:probe(b,f.read_text(encoding='utf8'),k) for k in ['reject','draft']},indent=2))
   if len(inputs)==40 or '--watch' not in sys.argv:break
   time.sleep(5)
  b.close()
