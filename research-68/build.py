from pathlib import Path
import hashlib,json,zipfile
root=Path(__file__).resolve().parent
baseline=root/'baseline'
release=root/'release'
src=root.parent/'research-64/UX-Instinct-v2.15.1-preview.zip'
with zipfile.ZipFile(src) as z:files={k:z.read(k) for k in z.namelist()}
def get(k):return files[k].decode()
def put(k,s):files[k]=s.encode()
guide=(root.parent/'research-67/candidate.md').read_bytes()
assert hashlib.sha256(guide).hexdigest()=='e55e19a65788363eba9573d2803296290df4724e8eeda0689bdb65dc4c4b3b19'
files['PROJECT-COMPACT.md']=guide
s=get('package/route.py')
s=s.replace(' if not intent(text):',r""" # A browser store used as the only backend still describes a local UI.
 text=re.sub(r'\b(?:localstorage|indexeddb|browser storage) as (?:(?:the|its|a|our) )?(?:only )?backend\b','browser storage',text)
 text=re.sub(r'\b(?:without|no|omit|skip|avoid|exclude) (?:a |the |any )?(?:network|connectivity|connection) (?:switch|toggle)\b',' ',text)
 if has(r'static (?:infographic|graphic|image|illustration|diagram)',text):return [],'',False,[]
 if not intent(text):""")
s=s.replace(' contextual(text,scene,include)\n',r""" contextual(text,scene,include)
 if has(r'(?:fix|repair|improve) (?:the )?search (?:on|in|for)',text) and has(r'website|site|page|web app',text):include('search')
 # Combine an interaction surface with an action before suggesting stateful behavior.
 readonly=has(r'read[ -]?only|view[ -]?only|static preview',text)
 if scene and has(r'(?:room|floor plan|layout|stage|exhibition|furniture|interior) (?:planner|designer|editor)|camera orbit',text):
  include('media')
 if scene and not readonly and not has(r'(?:without|no|disable|avoid|omit) (?:any )?(?:object |part )?(?:movement|dragging|manipulation|repositioning)',text):
  moving=r'(?:drop|drag(?:ging)?|move|moving|place|reposition|arrange|rearrange|translate|rotate)'
  objects=r'(?:chairs?|furniture|lights?|props?|objects?|pieces?|parts?|plinths?|blocks?|fixtures?|models?|items?|boxes|cubes?|meshes|sculptures?|seats?|tables?)'
  if has(moving+r' (?:the |a |an |my |these |selected |individual |each |one |two |three |some |small |large ){0,4}'+objects,text) and not has(r'(?:without|do not|no|disable|skip) '+moving,text):
   include('manipulation')
   include('media')
 if not readonly and has(r'(?:journal|notebook|diary|logbook)s?',text) and has(r'(?:write|writing|compose|edit|record|save|add|keep|continue|draft|resume) (?:my |a |the |daily |short |new |their |your |private |personal |own ){0,3}(?:entries|entry|notes?|stories|chapters?|drafts?|pages?)|(?:journal|diary|logbook) for (?:short |daily |personal )?entries',text):
  include('editor')
  include('reentry')
 if not readonly and has(r'(?:manuscript|document|text|prose|article|recipe) editor|word processor',text) and has(r'(?:proposed|suggested) (?:edits|replacements|changes)',text) and not has(r'(?:no|without|skip|omit) (?:proposed|suggested) (?:edits|changes|replacements)',text):
  include('reviewedits')
 if has(r'chat|messaging|messenger|conversation',text) and has(r'(?:network|connectivity|connection) (?:switch|toggle)|messages? (?:wait|queue) until (?:the )?(?:signal|network|connection) (?:comes back|returns)',text) and not has(r'(?:no|without|disable|exclude) (?:an? )?(?:offline (?:sending|mode)|outbox)|(?:remove|disable|drop) (?:the )?(?:network|connection|connectivity) (?:toggle|switch)|only online sending|online.only',text):
  include('outbox')
""")
s=s.replace('def deferred(msg,script=None):',"""def fallback(ids):
 # Single, fixed reminder for hosts without local command execution.
 for key,cue in (
  ('manipulation','Escape reverts the active drag. Undo one move per release. Keep camera separate.'),
  ('outbox','Send an unchanged draft once across tabs. Keep later typing and intentional repeats.'),
  ('reviewedits','Undo a review decision together with its text. Keep earlier typing intact.'),
  ('reentry','Resume the saved selection on intent. An older tab must never revive finished work.'),
  ('chat','Keep drafts per conversation. Ignore composition. Keep newer typing after sending.'),
  ('media','Scope F to the viewer. Keep exit reachable and end interrupted drags.')):
  if key in ids:return cue
 return 'Check the primary action and a likely interruption.'

def deferred(msg,script=None):""")
s=s.replace("'Make targeted changes within that design. If tools are unavailable, check the primary action and a likely interruption yourself. '","'If tools fail, apply this when relevant. '+fallback(ids)+' '")
cards=json.loads(get('package/library.json'))
d={c['id']:c for c in cards}
d['manipulation']['text']='A gizmo or object drag must not orbit the camera. Keep the pivot. Snapshot on grab. Escape restores the pose and ends capture. Clear on release, blur, cancel or lost capture. Commit each changed drag as one scene undo step. Ctrl/Cmd+Z undoes, add Shift to redo. Leave camera and typing alone. Pinch without moving the object or leaving a drag active.'
d['outbox']['text']='Deliver once on a normal reconnect. Reuse the room and operation ID for an unchanged draft across tabs and retries. Only edits get new IDs. A stale tab must not erase a send. Keep drafts separate. Serialize by ID. Test two tabs and deliberate repeats. Simulate lost receipts only in tests.'
d['reentry']['text']='Restore eligible non-secret work by account and record. Keep step, field and range. Resume on intent. Respect clicks. Never replay submissions. Retire the completed revision. An older tab moving the caret must not revive it. Save real new edits separately. Save a fresh copy and reopen it. Check storage failure.'
d['reentry']['extra']='Clamp offsets and avoid focus theft at load. Keep notices clear of Save. Test two tabs, then reopen the second field.'
d['media']['text']='Share native fullscreen with focused F. Keep exit inside. Sync on fullscreenchange and Escape. Skip typing, IME, 229, repeats, modifiers and handled keys. Preserve editor F for framing.'
for folder in ('package','ux-instinct/scripts'):
 put(folder+'/route.py',s)
 put(folder+'/library.json',json.dumps(cards,ensure_ascii=False,indent=1)+'\n')
for k in ('ux-instinct/SKILL.md','PROJECT-GUIDE.md'):
 text=get(k)
 text=text.replace('Keep focus still on page load.', 'Keep focus still on page load. A selection change in an old tab must never recreate completed work.')
 put(k,text)
k='ux-instinct/SKILL.md'
put(k,get(k).replace('## Check both outcomes',"""If neither command nor catalog is available, use only the relevant fallback. In shared chat, keep one send ID per unchanged draft revision across tabs and retries. New typing is a fresh revision. In text review, undo the decision and replacement together. On a movable 3D object, Escape cancels the current drag and a committed drag is one undo step. Keep camera motion separate.

## Check both outcomes"""))
k='README.md'
text=get(k).replace('2.15.1 preview','2.16.0 preview')
text=text[:text.index('This preview changes')]+"""This preview updates the portable skill, project hook and optional compact guide. The router recognizes more locally stored chats, journal entries, proposed edits and 3D object moves. The project hook supplies one short fallback if local tools fail. Use the existing install instructions in a clean test project. Earlier app studies used project instructions. Selector checks cannot establish whether a model will choose the skill or whether users prefer a design.

"""+text[text.index('## Try it'):]
put(k,text)
if (root/'test_transfer.py').exists():files['test_transfer.py']=(root/'test_transfer.py').read_bytes()
dest=root/'UX-Instinct-v2.16.0-preview.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):
  z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 z.extractall(release)
print(hashlib.sha256(dest.read_bytes()).hexdigest())

