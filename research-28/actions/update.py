from pathlib import Path
import json,hashlib,gzip,re,zipfile,sys,subprocess,tempfile
root=Path(__file__).resolve().parent
prev=root.parent/'language'
sys.path[:0]=[str(root.parent),str(root.parent/'context'),str(root.parent/'focus'),str(prev)]
import probes,field_cases,unseen,guide_probe
sha=lambda b:hashlib.sha256(b).hexdigest()
archive=prev/'UX-Instinct-v2.9.1.zip'
assert sha(archive.read_bytes())=='ad3a9fcd37ddd2b00620c0461c41879d78b540871eb702056346eb2b2fce6a98'
release=root/'release'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
def read(f):return (release/f).read_text(encoding='utf8')
def put(f,s):
 (release/f).write_text(s,encoding='utf8')
 if f not in names:names.append(f)
notes=(root/'guide.template.md').read_text(encoding='utf8')
guide_data=json.loads((prev/'guide-results.json').read_text())['cases']
locators={str(x['id']):x['source'] for x in guide_data if f"@{x['id']}@" in notes}
for i,x in locators.items():
 with gzip.open(root.parent.parent/'collection/raw'/x['family']/x['file']) as lines:line=next(l for n,l in enumerate(lines) if n==x['row'])
 assert sha(line)==x['digest'] and json.loads(line)['url']==x['url']
 notes=notes.replace(f'@{i}@',x['url'])
assert '@' not in notes and len(locators)==13
(root/'locators.json').write_text(json.dumps(locators,indent=2))
put('ux-instinct/references/commands.md',notes)
put('ux-instinct/SKILL.md',read('ux-instinct/SKILL.md').replace('[undoing review decisions,','[scheduled sends, message search, snapshots and tree selection](references/commands.md), [undoing review decisions,'))
a=json.loads(read('package/library.json'))
by={x['id']:x for x in a}
req=json.loads(read('requests.json'))
def add(key,pattern,rule,example):
 a.append(dict(id=key,pattern=pattern,text=rule))
 req[key]=example
add('dispatch',r'(?:schedule|scheduled|scheduling|reschedule|rescheduling|delayed) (?:a |an |the |outgoing |chat |direct |team ){0,3}messages?|message schedul(?:e|es|ing)|(?:send|deliver) (?:a |the |this |chat ){0,3}messages? (?:later|tomorrow|at .+)|(?:chat|messenger) (?:with )?send later',
 'Keep scheduled messages distinct from sent ones. Show destination, time and zone. Reschedule or cancel the same job. Recheck permission at delivery. If delivery races cancellation, report the actual result. Preserve other drafts. Never imply a tab timer delivers while closed.',
 'Add scheduled messages to the chat.')
add('findmessage',r'(?:find|search|searching|look up) (?:for |through |my |older |old |past |previous |all |chat |direct |channel |team ){0,4}messages?|(?:message|conversation|chat) search|search (?:a |the |across |within |in |all ){0,3}(?:conversations?|chat history|chat rooms?|channels?)',
 'Keep the search scope explicit. Jump to the exact message ID with context. Return to the private query, focused result and position. Test duplicate snippets across rooms and revoked access. A preview alone must not mark a whole thread read.',
 'Enable message search in the messenger.')
add('snapshots',r'(?:recover|restore|compare|preview|browse|open) (?:a |the |an |older |last |previous |saved |file |document |note ){0,3}snapshots?|(?:note|file|document|draft) recovery|snapshot history|sync history|(?:document|editor|note|file) snapshots?',
 'Identify which document and revision a snapshot contains. Preserve current edits during preview and cancel. After restore, reopen the chosen result and verify its contents. Keep copies distinct. Avoid promising retention or backups the storage layer cannot provide.',
 'Add file recovery to our notes editor.')
add('selectiontree',r'(?:tree (?:sync |synchronized )?selection|sync (?:tree )?selection|synchroni[sz]e (?:the )?(?:scene tree|selection|hierarchy)|linked (?:model tree|scene tree|outliner)|(?:model|scene|assembly|component) tree)',
 'When linked, map viewport and tree to stable object IDs. Reveal a selected child in collapsed ancestors without stealing focus. Respect multi-selection and hidden items. Expanding alone must not select. Check both directions after reordering or changing part names.',
 'Build a 3D viewer with a model tree.')
by['picking']['pattern']+=r'|(?:entity |mesh |part |depth )?picking|box element selection|(?:tree )?sync selection'
by['framing']['pattern']+=r'|fit all(?: visible)?|box zoom|zoom (?:to|into) (?:a |the )?(?:rectangle|region|area)|frame all'
by['manipulation']['pattern']+=r'|(?:3d |viewport )?camera controls?'
by['historyscope']['pattern']+=r'|co[ -]?editing (?:a |the |shared )?(?:document|file|manuscript)s?|real.time (?:document )?co[ -]?editing'
by['reviewedits']['pattern']+=r'|(?:document|editor) collaboration tab'
s=read('package/route.py')
s=s.replace("  if e['id'] in {'picking','framing'} and not scene:continue",r"""  if e['id'] in {'picking','framing','selectiontree'} and not scene:continue
  if e['id']=='manipulation' and not scene:ms=[m for m in ms if 'camera controls' not in m[0] and m[0]!='camera control']
  if e['id']=='snapshots' and has(r'virtual machine|database|backup server|unit tests?|test snapshots?|visual regression|cloud storage console|infrastructure|disk image|volume snapshot|cluster',text):continue
  if e['id']=='picking':
   ms=[m for m in ms if not re.match(r' (?:a |the |an )?(?:colou?rs?|file|date|font|theme|avatar|background|name|sound|image|size|language|time)\b',text[m.end():])]
  if e['id'] in {'dispatch','findmessage','snapshots','selectiontree'}:
   ms=[m for m in ms if not re.search(r'\b(?:no|without|omit|exclude|disable|skip|do not add|don.t add) (?:an? |the |any )?(?:(?:[\w-]+ ){1,4}(?:or|and) (?:a |the )?)?$',text[:m.start()])]""")
s=s.replace("  if ms:hits.append",r"""  if e['id'] in {'dispatch','findmessage'} and has(r'event bus|message broker|email inbox|mail client|email messages|message bus|dead.letter queue|error messages?|kafka|rabbitmq',text) and not has(r'chat|messenger|conversation',text):continue
  if ms:hits.append""")
s=s.replace(' active={h[3] for h in hits}',r""" if has(r'collaboration tab',text) and has(r'document editor|manuscript editor|word processor',text) and not has(r'(?:no|without|skip|disable|omit) (?:a |the )?collaboration tab',text):
  include('reviewedits')
 active={h[3] for h in hits}
 if 'dispatch' in active:
  include('chat')
  include('outcome')
 if 'findmessage' in active:
  include('chat')
  include('search')
 if 'selectiontree' in active:
  include('media')
  include('picking')
 if 'snapshots' in active:
  include('versions')
  if has(r'recover|recovery|restore',text):include('reentry')""")
s=s.replace("specific={'linkscope'","specific={'dispatch','findmessage','snapshots','selectiontree','linkscope'")
for folder in ('package','ux-instinct/scripts'):
 put(folder+'/route.py',s)
 put(folder+'/library.json',json.dumps(a,ensure_ascii=False,indent=2)+'\n')
put('requests.json',json.dumps(req,ensure_ascii=False,indent=2)+'\n')
for name in ['test_evidence.py','test_router.py','INSTALL.md','SOURCES.md']:
 content=read(name).replace('),87)', '),91)').replace('87 topics','91 topics').replace('v2.9.1 design-first','v2.10 design-first')
 if name=='SOURCES.md':content+='\n[2.10 command checks](ux-instinct/references/commands.md) link 13 archived product guides.\n'
 if name=='INSTALL.md':content+='\nVersion 2.10 adds scheduling, message search, file snapshots and linked scene trees. It keeps the existing routing budget.\n'
 put(name,content)
m=probes.load(root)
results=dict(legacy=probes.score(m),field=field_cases.run(root),later=unseen.evaluate(root),guides=guide_probe.score(m,guide_data))
(root/'results.json').write_text(json.dumps(results,indent=2))
print('legacy',results['legacy']['errors'][:4])
for k in ['field','later','guides']:print(k,[i for i,r in enumerate(results[k]) if not r.get('passed',r.get('hit'))])
print('catalog',[(k,m.select(q)[0]) for k,q in req.items() if k not in m.select(q)[0]])


if '--package' not in sys.argv:raise SystemExit()
assert not results['legacy']['errors']
assert all(x.get('passed',x.get('hit')) for k in ['field','later','guides'] for x in results[k])
put('test_commands.py',(root/'test_commands.py').read_text(encoding='utf8'))
files={k:(release/k).read_bytes() for k in sorted(names)}
with tempfile.TemporaryDirectory() as tmp:
 archive=Path(tmp)/'UX-Instinct-v2.10.zip'
 with zipfile.ZipFile(archive,'w') as z:
  for k,b in files.items():z.writestr(zipfile.ZipInfo(k),b,compress_type=zipfile.ZIP_DEFLATED)
 target=Path(tmp)/'clean'
 with zipfile.ZipFile(archive) as z:z.extractall(target)
 assert all((target/k).read_bytes()==b for k,b in files.items())
 subprocess.run([sys.executable,'-m','unittest','discover'],cwd=target,check=True)
 payload=archive.read_bytes()
 (root/archive.name).write_bytes(payload)
 (root/'manifest.json').write_text(json.dumps(dict(archive=sha(payload),files={k:sha(v) for k,v in files.items()}),indent=2))
 print(sha(payload))
