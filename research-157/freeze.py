from pathlib import Path
import hashlib,zipfile,subprocess,json,sys
assert not Path('freeze.json').exists()
src=Path('../research-150')
release=Path('../research-156')
archive=next(release.glob('UX*.zip'))
def write(name,s):Path(name).write_bytes(s.encode())
write('brief.txt',"Build Plinth, a working exhibition desk for a design museum. Curators rewrite wall labels and chat with installers about each exhibit. There are three exhibits called Paper Orbit, Signal Loom and Folded Light. Give each exhibit an original illustration of its sculpture, a gallery location, opening date, different wall label and its own populated conversation. Include a connection switch for working offline and an outbox. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.")
write('protocol.md',"""Plinth is a fresh app prompt using a familiar category of language from the routing tests. Test v2.17.30 against fresh unassisted output on Astra 6.3 and Sol 6.2 at medium reasoning. Two runs per model and condition, paired by ordinal. No aesthetic skill, retries for quality, or UX criteria in the brief. Run the local hook and supply its output inline to the assisted arm. Leave a missed activation empty. This tests routing without measuring host discovery.

The primary endpoint requires editing the wall label while retaining a chat draft, reopening with both edits, keeping independent edits from two tabs, protecting the next draft while delivering a queued message once, surviving an offline close with intentional repeats in separate exhibits, preserving native chat undo after Send, and continuing to type without clicking after Send online and offline. Also measure separately whether immediate typing or deliberate changes of focus are respected. Report initial phone fit and human design votes separately. Use original files for scores. Live galleries may use storage adapters.""")
for f in ['study.py','host.py','common.py','frames.py','inspect_ui.py','layout.py','opaque.py','startup.py','exercise.py','workflow.py','chat_history.py','continuity.py','interrupt.py','queued.py','stale.py','small.py','adaptercheck.py','preview.py','child-storage.js','bridge.py','keytrace.py']:
 s=(src/f).read_text(encoding='utf8')
 if f=='study.py':s=s.replace("  if args[2]!='nudge':continue","")
 if f=='host.py':s=s.replace('research-148','research-156').replace('2.17.28','2.17.30').replace('5cb03473cb0227eb2bc75819b67f3d5ab6f3134bc7c0fe76aa3d437e0447bb7f',hashlib.sha256(archive.read_bytes()).hexdigest())
 write(f,s)
Path('fix').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
from study import *
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
write('revised.txt',hint)
write('freeze.json',json.dumps(sign(),indent=2))
write('selectors.json','{}')
print(len(hint),hint[:300],hint[-230:])
