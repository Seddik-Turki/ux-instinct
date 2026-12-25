from pathlib import Path
import hashlib, re,json,subprocess,sys
src=Path('../research-101')
def read(name):return (src/name).read_text(encoding='utf8')
def write(name,s):Path(name).write_text(s,encoding='utf8')
for f in ['study.py','guard.py','overlap.py','timing.py','scout.py','reopen.py','run.py','supplement.py','restart.py','brief.txt','candidate/library.json']:
 s=read(f).replace('durable','recoverable') if f.endswith('.py') else read(f)
 if f=='overlap.py':
  s=s.replace('def item(name):',"""last=work.parent/'research-101'
cfg.update(read(last/'selectors.json'))
def item(name):
 if name.endswith('durable'):return last/'outputs'/(name+'.html')""").replace("if not f.stem.endswith('recoverable'):return matches(f)","if not f.stem.endswith(('recoverable','durable')):return matches(f)")
 write(f,s)
arc='UX-Instinct-v2.17.10-candidate.zip'
digest=hashlib.sha256((src/arc).read_bytes()).hexdigest()
write('host.py',re.sub(r"=='[0-9a-f]{64}'","=='"+digest+"'",read('host.py').replace('research-100/UX-Instinct-v2.17.9-candidate.zip','research-101/'+arc)))
s=read('candidate/route.py')
anchor="   return (stage+'Then, before finishing, apply this when relevant. '+cue"
assert s.count(anchor)==1
sentence=' In version history, preview and restore. Before restoring, save current notes as a recoverable version. Apply restore as one undoable edit. Reopen and check both versions and the untouched chat draft.'
s=s.replace(anchor,r"""   if mixed and re.search(r'\b(?:saved versions|version history|earlier versions)\b',msg,re.I) and not re.search(r'\b(?:no|without|disable|omit|exclude|avoid|read.only|preview.only|no need for) (?:a |any )?(?:saved versions|version history|restore|restoring|earlier versions)\b|\b(?:view|preview|read)[ -]only\b',msg,re.I):
    cue+="""+repr(sentence)+'\n'+anchor)
write('candidate/route.py',s)
hint=read('proposed.txt').strip().replace(' Keep the focal point',sentence+' Keep the focal point')
output=subprocess.check_output([sys.executable,'candidate/route.py','hook-inline'],input=json.dumps(dict(prompt=read('brief.txt').strip())),encoding='utf8')
assert json.loads(output)['hookSpecificOutput']['additionalContext']==hint
write('proposed.txt',hint)
write('protocol.md','One frozen inline run per model on the existing synthetic brief. Historical plain and 2.17.10 arms. No editing or quality retries. Require accessible version restoration, undo and redo in notes, saved previous text visible in history after reopening with chat intact. Check isolation between rooms, offline queue, concurrent writes and send timing separately. No design preference inferred. Compare storage evidence to visible version previews.')
print(len(hint))


