from details import *
import time
prior=root/'prior'
prior.mkdir(exist_ok=True)
for arm in ('control','guided'):
 for ext in ('html','json'):
  src=root.parent/'research-71/outputs'/('page-astra-'+arm+'.'+ext)
  shutil.copyfile(src,prior/src.name)
def reopen(tab,r,w):
 p=tab()
 x=text(p)
 x.focus()
 x.press('Control+Home')
 p.keyboard.insert_text('At low tide. ')
 p.wait_for_timeout(260)
 r['before']=state(p)
 select(p,'Accept')
 r['applied']=state(p)
 p.wait_for_timeout(900)
 p.close()
 q=tab()
 q.wait_for_timeout(230)
 r['pairs']=q.evaluate('Object.entries(localStorage)')
 r['returned']=state(q)
 r['restored']=r['returned']==r['applied'] and 'rocky' in r['applied']['text'] and not r['applied']['pending']
 text(q).focus()
 q.keyboard.press('Control+z')
 q.wait_for_timeout(290)
 r['undo']=state(q)
 r['undone']=r['restored'] and r['undo']==r['before']
 q.keyboard.press('Control+Shift+z')
 q.wait_for_timeout(290)
 r['redo']=state(q)
 r['redone']=r['undone'] and r['redo']==r['applied']
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in [prior/'page-astra-control.html',prior/'page-astra-guided.html',out/'page-astra-guided.html']:
   dest=f.with_suffix('.results')
   if dest.exists():continue
   deadline=time.monotonic()+320
   while not f.with_suffix('.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(4)
   data=suite(b,f,[accept,reject,history,reopen])
   dest.write_text(json.dumps(data,indent=1))
  b.close()
