"""Execute local candidates on isolated browser pages. Run in repo root."""
from playwright.sync_api import sync_playwright
from bench import dashboard,transfer
from pathlib import Path
import sys,json,time
def score(tasks,watch):
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome')
  while True:
   n=0
   for task in tasks:
    dest=Path('scores')/task;dest.mkdir(parents=True,exist_ok=True)
    for meta in sorted((Path('results')/task).glob('*.json')):
     n+=1
     output=dest/meta.name
     if output.exists():continue
     js=meta.with_suffix('.js').read_text(encoding='utf8')
     data=dashboard.grade(b,js) if task=='dashboard' else transfer.grade(b,task,js)
     data['browser']=b.version
     output.write_text(json.dumps(data,indent=2))
     print(task,meta.stem,sum(map(all,data['pairs'].values())),sum(data['core'].values()),len(data['errors']),flush=True)
   if n>=watch:break
   time.sleep(4)
  b.close()
if __name__=='__main__':score(sys.argv[2:],int(sys.argv[1]))
