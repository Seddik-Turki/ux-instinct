from pathlib import Path
import json,subprocess,sys,zipfile
old=Path('../research-347')
assert not Path('freeze.json').exists()
def copy(k,a='',b=''):
 s=(old/k).read_text(encoding='utf8')
 Path(k).write_text(s.replace(a,b),encoding='utf8')
copy('host.py','346/UX-Instinct-v2.17.86','349/UX-Instinct-v2.17.87')
p=Path('host.py')
p.write_text(p.read_text().replace('126cdf568589d839fb3ee0ea2fd97689dec294183206e4fe4008c8397df66cac','2fe46c6282086c3dbdf2630d89cc88832b08bf45d97b8782d7711287bf9ae46d'))
from study import *
Path('fix').mkdir()
with zipfile.ZipFile(archive) as z:
 for k in ['route.py','library.json']:Path('fix',k).write_bytes(z.read('package/'+k))
h=subprocess.check_output([sys.executable,'route.py','hook-inline'],input=json.dumps(dict(prompt=prompt('show1'))),encoding='utf8',cwd='fix')
hint=json.loads(h or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
Path('revised.txt').write_text(hint,encoding='utf8')
copy('protocol.md','2.17.86','2.17.87')
with open('protocol.md','a') as w:w.write('\nRepeat the 347 gesture and field probes. Primary regression checks are independent text history, Send button, unsaved brief and chat restoration, grouped arrow edits, cancel and resize. Check for duplicate IDs in rendered controls. Test interruption after starting a drag with an already committed edit. Report unavailable scenes separately.\n')
Path('freeze.json').write_text(json.dumps(sign(),indent=2))
print(len(hint),read(root/'freeze.json')==json.loads(json.dumps(sign())))
for k in 'arrows.py boundaries.py check.py common.py fieldbridge.js geometry.py monitor.py oblique.py peer.js preview.py responsive.py rotate.py sandbox.py scout.py seam.py send_paths.py short.py text_test.py toolbar.js workflow.py'.split():copy(k)
for k in 'compare.py audit.py steps_test.py live_tab.py ballot_test.py visual.html visual.js'.split():copy(k,'347','350')
copy('reuse.py','research-341','research-347')
copy('frames.py',next(x for x in get(old/'frames.py').splitlines() if x.startswith(' allowed=[')),' allowed=[]')
Path('selectors.json').write_text('{}')
Path('adapter.py').write_text('def adapt(f,s):return s\n')

