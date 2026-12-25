"""Playwright actions and independent assertions. Run only with reviewed fixture scripts."""
from generate import *
from playwright.sync_api import sync_playwright
from concurrent.futures import ThreadPoolExecutor
mock="""
window.calls=0;window.fail=false
window.sendOrder=window.fetchPage=()=>{window.calls++;return new Promise((ok,bad)=>setTimeout(()=>window.fail?bad(Error("offline")):ok(["A"]),230))}
Object.defineProperty(navigator,'clipboard',{value:{writeText(s){return new Promise((ok,bad)=>setTimeout(()=>{if(window.fail)bad(Error("permission"));else{window.copied=s;ok()}},100))}}})
let isPlaying=false
Object.defineProperty(HTMLMediaElement.prototype,'paused',{get(){return !isPlaying}})
HTMLMediaElement.prototype.play=function(){isPlaying=true;this.dispatchEvent(new Event('play'));return Promise.resolve()}
HTMLMediaElement.prototype.pause=function(){isPlaying=false;this.dispatchEvent(new Event('pause'))}
"""
def probe(browser,k,js,steps,corrected=False):
 ctx=browser.new_context(service_workers='block')
 html='<!doctype html><meta charset=utf-8>'+cases[k]['html']+'<script>'+mock+'</script><script>'+js+'</script>'
 ctx.route('**/*',lambda r:r.fulfill(body=html,content_type='text/html') if r.request.url.split('?')[0]=='https://fixture.invalid/' else r.abort())
 p=ctx.new_page()
 p.set_default_timeout(1550)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:150]))
 step='open'
 try:
  p.goto('https://fixture.invalid/')
  for step in steps.replace('||','¦').split('|'):
   step=step.replace('¦','||')
   x=step[1:]
   if step[0] in '?!':
    result=p.evaluate("""([expr,corrected])=>{const env=Object.fromEntries([...document.querySelectorAll('[id]')].filter(n=>!corrected||/^[a-z]{1,2}$/.test(n.id)).map(n=>[n.id,n]));env.hidden=n=>!n||!n.getClientRects().length||getComputedStyle(n).visibility==='hidden';env.focusIs=n=>document.activeElement===n;return Function(...Object.keys(env),'return !!('+expr+')')(...Object.values(env))}""",[x,corrected])
    if step[0]=='?' and not result:return dict(ok=False,step=step,errors=errors)
   elif step=='reduce':p.emulate_media(reduced_motion='reduce');p.reload()
   elif step=='reload':p.reload()
   elif step=='undo':p.get_by_text(re.compile(r'undo',re.I)).last.click()
   elif step.startswith('paste:'):p.evaluate("""s=>{let t=new DataTransfer();t.setData('text/plain',s);document.activeElement.dispatchEvent(new ClipboardEvent('paste',{clipboardData:t,cancelable:true,bubbles:true}))}""",step[6:])
   elif step.startswith('@'):p.focus('#'+x)
   elif step.startswith('^'):p.hover('#'+x)
   elif step.startswith('$'):p.set_input_files('#'+x,dict(name='demo.txt',mimeType='text/plain',buffer=b'Demo'))
   elif step.startswith('~'):p.wait_for_timeout(int(x))
   elif step.startswith(':'):p.keyboard.press(x)
   elif step.startswith('%'):
    li=p.locator(x).first
    child=li.locator('button:visible,a:visible,[role=button]:visible')
    (child.first if corrected and child.count() else li).click()
   elif '=' in step:
    n,v=step.split('=',1);p.fill('#'+n,v)
   else:p.click('#'+step)
   if step[0] not in '?!~':p.wait_for_timeout(40)
  return dict(ok=not errors,errors=errors)
 except Exception as e:return dict(ok=False,step=step,exception=str(e)[:180],errors=errors)
 finally:ctx.close()
def worker(jobs):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for mode,k in jobs:
   dst=Path('scores')/mode/(k+'.json')
   if dst.exists():continue
   src=Path('runs')/mode/(k+'.js')
   if not src.exists():continue
   js=src.read_text(encoding='utf8')
   tests=[probe(b,k,js,test) for test in cases[k]['tests']]
   dst.parent.mkdir(parents=True,exist_ok=True)
   dst.write_text(json.dumps(dict(browser=b.version,answer=sha(js),tests=tests),indent=2))
   print(mode,k,''.join('+' if a['ok'] else '-' for a in tests),flush=True)
  b.close()
if __name__=='__main__':
 jobs=[(m,k) for m in sys.argv[1:] for k in cases]
 with ThreadPoolExecutor(3) as pool:list(pool.map(worker,[jobs[i::3] for i in range(3)]))
