from pathlib import Path
import sys
sys.argv=['capture.py','280']
base=Path('../research-289')
code=(base/'probe.py').read_text().split('with sync_playwright() as pw:')[0]
exec(code.replace(" z=start(tab,name)"," z=tab()\n r['pairs']=saved(z)\n z.wait_for_timeout(750)\n act(z,name,'home')"))
folder=Path('practice')
folder.mkdir(exist_ok=True)
patch=lab/'preserve.html'
name='show2-astra-nudge'
assert sha(patch.read_bytes())==read(patch.with_suffix('.json'))['output']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for k in ['note','chat']:
  with application(b,patch,1280) as (tab,errors):
   r=dict(source=sha(patch.read_bytes()),errors=errors)
   exercise(tab,name,k,r)
   assert r['setup'] and not errors and all(r['stored']) and r['final']['a']
   (folder/(k+'.json')).write_text(json.dumps(r))
   print(k,len(r['pairs']),flush=True)
 b.close()
