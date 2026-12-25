from pathlib import Path
import zipfile,hashlib,re,sys,subprocess,json
src=Path('../research-107')
def get(n):return (src/n).read_text(encoding='utf8')
def put(n,s):Path(n).write_text(s,encoding='utf8')
arc=src/'UX-Instinct-v2.17.11-candidate.zip'
digest=hashlib.sha256(arc.read_bytes()).hexdigest()
assert digest=='55be4191623c0341cbc2a6d5433270045203910060f269086431bed37227828b'
with zipfile.ZipFile(arc) as z:
 route=z.read('package/route.py').decode()
 Path('candidate/library.json').write_bytes(z.read('package/library.json'))
changes=[('Never swap drafts on blur or between pointerdown and click.', 'Never replace nonempty drafts on storage events, blur or pointerdown through click.'),('After success retire that composer and clear only that revision.', 'On success retire composer and clear only that revision.'),('Give each message a unique ID.', 'Use a unique ID per message.'),('Close all tabs and check drafts in a fresh tab.', 'Close all tabs. Verify drafts in a fresh tab.'),('Use addEventListener for compositionend and save confirmed text immediately without blur.', 'On compositionend via addEventListener save confirmed text before blur.')]
for a,b in changes:
 assert route.count(a)==1,(a,route.count(a))
 route=route.replace(a,b)
put('candidate/route.py',route)
put('packaged.txt',get('packaged.txt'))
put('brief.txt',get('brief.txt'))
hint=json.loads(subprocess.check_output([sys.executable,'candidate/route.py','hook-inline'],input=json.dumps(dict(prompt=get('brief.txt').strip())),encoding='utf8'))['hookSpecificOutput']['additionalContext']
assert len(hint)<=1450 and 'storage events' in hint
put('proposed.txt',hint)
print(len(hint))
put('host.py',re.sub(r"=='[0-9a-f]{64}'","=='"+digest+"'",get('host.py').replace('research-101/UX-Instinct-v2.17.10','research-107/UX-Instinct-v2.17.11')))
for n in ['scout.py','guard.py','restart.py','intervene.py','timing.py','supplement.py','overlap.py','run.py','reopen.py','coverage.py','integration.py','routing.py']:
 s=get(n).replace("endswith('compact')","endswith(('packaged','pinned'))").replace("('compact','durable'","('packaged','pinned','durable'").replace("glob('*-compact.html')","glob('cue-*.html')").replace("name='cue-'+model+'-compact'","name='cue-'+model").replace('[101,107]','[107,108]')
 put(n,s)
s=get('study.py').replace('m,"compact") for k in tasks for m in models','m,a) for k in tasks for m in models for a in ("packaged","pinned")').replace("'guard.py']","'guard.py','packaged.txt','intervene.py','restart.py','supplement.py']").replace("write_bytes((root/'candidate'/n).read_bytes())","write_bytes(z.read('package/'+n) if arm=='packaged' else (root/'candidate'/n).read_bytes())").replace("hint==get(root/'proposed.txt')","hint==get(root/('packaged.txt' if arm=='packaged' else 'proposed.txt'))").replace("  generate(*args)","  if len(sys.argv)>2 and args[2]!=sys.argv[2]:continue\n  generate(*args)")
put('study.py',s)
put('protocol.md','One fresh generation per model and arm with automatic inline activation on the same synthetic brief. Compare exact 2.17.11 archive to explicit nonempty draft protection. No manual edits or quality retries. Historical plain apps. Require both local revisions intact before click, correct message sent, newer draft recovered at 0/125/250 ms twice each. Separately change storage after pointerdown before release. Check the still visible draft and final state separately. Verify restored versions, undo, composition, offline and restart behaviors. Report missing functionality explicitly. No human preference inferred.')
