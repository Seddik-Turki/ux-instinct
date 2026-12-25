import hashlib,zipfile,json
from pathlib import Path
base=Path('../research-75/UX-Instinct-v2.16.3-preview.zip')
assert hashlib.sha256(base.read_bytes()).hexdigest()=='159f340a5d7d53f64ce4637aa6d2fc6363de0a79580243078a4df762cb5326cb'
with zipfile.ZipFile(base) as z:
 z.extractall('baseline')
 files={k:z.read(k) for k in z.namelist()}
def sub(k,a,b):
 assert files[k].count(a.encode())==1,(k,a)
 files[k]=files[k].replace(a.encode(),b.encode())
cue='Keep IME preedit local. Never sync, queue or send it. Protect composition from incoming updates. Publish confirmed edits only.'
for folder in ['package/','ux-instinct/scripts/']:
 k=folder+'route.py'
 sub(k,'Keep drafts per conversation. Ignore composition. Keep newer typing after sending.','Keep drafts per room and newer typing after send. Keep IME preedit local until confirmed. Never sync or send it.')
 sub(k,'Send an unchanged draft once across tabs. Keep later typing and intentional repeats.', 'Keep IME preedit local. Never sync or queue it. Send unchanged drafts once across tabs. Keep later edits and intentional repeats.')
 k=folder+'library.json'
 old=next(x['text'] for x in json.loads(files[k]) if x['id']=='chat')
 new='Keep configured keys and hints at every width. Only new compact chats without bindings default to Enter for nonblank sends, Shift+Enter for lines. Guard 229. Keep IME preedit local. Never sync, queue or send it. Protect composition from updates. Per-room drafts need reload support. Save room, draft revision and payload. Clear only that revision in its original room on success. Keep newer or failed drafts.'
 print('characters',len(old),len(new))
 assert len(new)<=len(old)
 sub(k,old,new)
sub('PROJECT-COMPACT.md','Ignore IME composition and key code 229.', 'Ignore key code 229. '+cue)
sub('ux-instinct/references/field.md','Respect per-paragraph direction and preserve selection during composition.', '''Respect per-paragraph direction and preserve selection during composition.

'''+cue+''' While one tab converts みなと to 港, check that the other tab cannot send the provisional spelling. Confirm, reopen and verify the draft. Cancel a second conversion and verify earlier typing. An explicit send must still work afterward.''')
sub('README.md','2.16.3 preview','2.16.4 preview')
sub('README.md','For 3D object edits,','Keep text under IME conversion local until confirmed, including across tabs and offline queues. For 3D object edits,')
files['test_preedit.py']=Path('test_preedit.py').read_bytes()
for folder in ['package/','ux-instinct/scripts/']:
 sub(folder+'route.py',' # Product descriptions and reporting tasks',r""" # Suppress only the noninteractive noun, leaving separate composers intact.
 text=re.sub(r'\bmessenger(?=[ -](?:bags?|satchels?)\b)','shoulder',text)
 text=re.sub(r'\b(?:chat|messaging)(?= (?:volume|analytics|statistics|metrics|transcripts?|notification (?:sounds?|preferences?|settings?))\b)','',text)
 # Product descriptions and reporting tasks""")

dest=Path('UX-Instinct-v2.16.4-preview.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None and all(z.read(k)==v for k,v in files.items())
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())

