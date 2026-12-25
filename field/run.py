from trial import *
import time,concurrent.futures
hosts=['frontend','vercel','frontend+vercel']
tags=[h+'-'+x for h in hosts for x in ['alone','active']]
def check(tag):
 out=Path('artifacts')/tag
 for i in range(170):
  if (out/'build.json').exists() and json.loads((out/'build.json').read_text())['results']['bundle']==0:break
  time.sleep(3)
 else:raise ValueError(tag+' build not ready')
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for width in [1360,390]:
   if not (out/(str(width)+'.json')).exists():test(b,tag,width)
  b.close()
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(check,tags))
