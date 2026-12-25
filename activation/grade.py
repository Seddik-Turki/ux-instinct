"""Apply unchanged tests and keep supplementary observations separate."""
from trial import *
from playwright.sync_api import sync_playwright
import audit
def scorepath(job):return A/'scores'/job[0]/path(job).with_suffix('.json').name
def grade(browser,job):
 task=job[0];f=path(job)
 js=f.with_suffix('.js').read_text(encoding='utf8')
 assert run.digest(js.encode())==json.loads(f.with_suffix('.json').read_text())['answer']
 if task=='dashboard':
  s=run.dashboard.grade(browser,js)
  s['replay']={k:audit.probe(browser,js,k) for k in ['reject','draft']}
 else:s=run.transfer.grade(browser,task,js)
 s.update(browser=browser.version,hash=run.digest(js.encode()))
 output=scorepath(job);output.parent.mkdir(exist_ok=True,parents=True)
 output.with_suffix('.pending').write_text(json.dumps(s,indent=2))
 output.with_suffix('.pending').replace(output)
 print(f,sum(map(all,s['pairs'].values())),len(s['errors']),flush=True)
def work(offset,total):
 jobs=plan()[offset::total]
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  while True:
   missing=[j for j in jobs if not scorepath(j).exists()]
   if not missing:break
   for j in missing:
    if path(j).with_suffix('.json').is_file():grade(b,j)
   if '--watch' not in sys.argv:break
   time.sleep(3)
  b.close()
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as pool:list(pool.map(lambda i:work(i,2),range(2)))
