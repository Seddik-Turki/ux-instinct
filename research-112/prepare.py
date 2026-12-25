from pathlib import Path
import hashlib,zipfile,json,re,subprocess,sys
old=Path('../research-98')
prev=Path('../research-110')
archive=prev/'UX-Instinct-v2.17.13-candidate.zip'
digest=hashlib.sha256(archive.read_bytes()).hexdigest()
assert digest=='8fa53452f540c5d38b2e03cae304efa254cd5c760bda52593c7d9346bc165366'
def read(f):return f.read_text(encoding='utf8')
def put(f,s):Path(f).write_text(s,encoding='utf8')
with zipfile.ZipFile(archive) as z:
 s=z.read('package/route.py').decode()
 Path('fix/library.json').write_bytes(z.read('package/library.json'))
anchor="   if mixed:\n    isolated="
assert s.count(anchor)==1
addition=r"""    cue+=' Show grab only over movable geometry and grabbing only during a drag.'
    if re.search(r'\b(?:list|table|sidebar|roster)\b',msg,re.I) and not re.search(r'\b(?:read.only|no list|without (?:a |the )?list|no keyboard|pointer.only|mouse.only)\b',msg,re.I):
     cue+=' Make existing object names focusable buttons. Click or Tab to select. Arrow keys nudge that object in screen directions by a small step. Keep focus, bounds and undo. Leave native inputs alone.'
"""
put('fix/route.py',s.replace(anchor,addition+anchor))
for f in ['brief.txt','common.py','probe.py','scout.py','camera.py']:put(f,read(old/f))
put('host.py',re.sub(r"=='[0-9a-f]{64}'","=='"+digest+"'",read(Path('../research-108/host.py')).replace('research-107/UX-Instinct-v2.17.11','research-110/UX-Instinct-v2.17.13').replace('timeout=380','timeout=640')))
s=read(old/'revised.py').replace("'revised.py'","'study.py'").replace('followup.json','freeze.json').replace("m,'revised'","m,'nudge'").replace('  generate(*args)','  if len(sys.argv)>2 and args[0]!=sys.argv[2]:continue\n  generate(*args)')
put('study.py',s)
hint=json.loads(subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps(dict(prompt=read(Path('brief.txt')).strip())),encoding='utf8'))['hookSpecificOutput']['additionalContext']
assert 'Arrow keys nudge' in hint
put('revised.txt',hint)
put('protocol.md','Test list selection, keyboard movement and pointer feedback after a split design and interaction vote. The reason for the preference is unknown. Same 3D brief, two fresh generations per model, original plain and previous arms historical. No app edits or quality retries. Click the drum name, press Right, verify only the drum moves, undo and redo, then Up in top view. Check focus and browser scrolling. Compare hover on draggable and empty points. Check capture loss, Escape, interruption and normal gestures independently. Keep appearance preferences separate.')
print(len(hint))
