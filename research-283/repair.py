from pathlib import Path
import sys
sys.argv=['repair.py','275']
base=Path('../research-282')
exec((base/'recovery.py').read_text().split('with sync_playwright()')[0])
name='show1-sol-nudge'
f=out/(name+'.html')
original=matches(f)['output']
assert original==read(base/'275'/(name+'.reopen'))['source']
patch=Path('repaired.html')
a='function finishKeys(write = false) {'
assert get(f).count(a)==1
patch.write_text(get(f).replace(a,a+'\n    if (keyMove) write = true;'),encoding='utf8')
patch.with_suffix('.json').write_text(json.dumps(dict(original=original,output=sha(patch.read_bytes()),manual=True)))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for testpath in ['282/recovery','282/interrupt','277/run']:
  source=Path('../research-'+testpath+'.py').read_text()
  exec(source[source.index('def trial('):source.index('with sync_playwright()')])
  with application(b,patch,1280) as (tab,errors):
   r=dict(original=original,source=sha(patch.read_bytes()),errors=errors)
   trial(tab(),name,r)
   Path(testpath.split('/')[1]+'.json').write_text(json.dumps(r))
   print(testpath,r['ok'],errors,flush=True)
   assert r['ok'] and not errors
 b.close()
