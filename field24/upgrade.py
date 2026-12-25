from pathlib import Path as P
import json,zipfile,hashlib
assert not P('frozen.json').exists()
src=P('../atlas-trial/release')
def read(n):return (src/n).read_text(encoding='utf-8-sig')
def put(n,s):P('release',n).write_text(s,encoding='utf8')
lib=json.loads(read('package/library.json'))
idx={e['id']:e for e in lib}
idx['chat'].update(pattern=idx['chat']['pattern']+r'|chats|conversations|(?:team|direct|private|group|instant|channel|room|threaded|secure) messag(?:es|ing)|discussion (?:threads?|rooms?|channels?)|message (?:threads?|inbox|history|board)|threaded (?:replies|discussions?)|reply to messages|inbox with replies|talk to each other|chat (?:workspace|app)',text="Chat: keep text, reply ID and actual picked files per thread, restoring on return. Snapshot thread and payload before sending. Ignore stale loads. On failure keep retry without overwriting new work. Enter sends nonblank chat, Shift+Enter adds a line. Respect IME including 229.",extra="Keep room identity and Send reachable at short mobile heights using a shrinkable scroll log and composer outside it. Offer a real file picker when sharing files. Follow incoming messages only near bottom, otherwise show a latest affordance. Keep older loading reachable without leaving the reading spot. Before prepending, record a visible message ID and its pixel offset, then correct the offset after layout. Quoted links fetch context by exact ID, highlight the target and return to the invoking message and offset.")
idx['media'].update(pattern=idx['media']['pattern']+r'|3[- ]?d (?:\w+ ){0,3}(?:viewer|preview|inspector|simulator|visuali[sz]er|explorer|scene|model|display|workspace|editor|studio|catalog|gallery|exhibit|showroom|object|rendering|configurator|sandbox|visuali[sz]ation)s?|(?:webgl|three\.js|orbit) (?:viewer|scene|canvas|experience)|orbit controls|inspect (?:a |the )?3d|interactive 3d',text="On a keyboard and pointer focusable viewer, F and a visible fullscreen toggle share one native request/exit path on the wrapper including controls. Sync on fullscreenchange including Escape. Ignore typing, IME, repeats, modifiers and handled keys. Preserve existing editor F for framing.",extra="Keep exit reachable and hit-test controls after resize. Handle rejection, with an explicit exit for a fallback. If presentation is fullscreen, reuse that toggle. Clearly distinguish any separate clean UI mode.")
route=read('package/route.py').replace(' # Keep optional details',r''' # Spend spare space on camera behavior only for interactive 3D.
 if 'media' in ids and has(r'3[- ]?d|webgl|three\.js|orbit controls|model viewer',text):
  note='For 3D inspection provide orbit, bounded zoom and pan that moves the pivot. Store an immutable initial view per object. Reset camera, target, orientation, zoom, projection and inertia together, preserving model edits. Capture the active pointer. Clear drag on up, cancel, lost capture or blur. Ignore stray moves. Support touch and buttons. Recompute aspect and drawing buffer at resize and fullscreen.'
  if len(body)+1+len(note)<=LIMIT:body+=chr(10)+note
 # Keep optional details''')
for d in ['package','ux-instinct/scripts']:
 put(d+'/route.py',route)
 put(d+'/library.json',json.dumps(lib,indent=2,ensure_ascii=False)+'\n')
put('ux-instinct/SKILL.md',read('ux-instinct/SKILL.md').replace('messaging, dashboards','messaging, threaded discussions, interactive 3D scenes, dashboards')+"""
For conversations and interactive viewers, consult [continuity checks](references/continuity.md) when testing state changes or input conflicts. Keep native bindings where the product already has a convention.
""")
put('ux-instinct/references/continuity.md',"""# Continuity checks

## Conversations

Compose a reply with a file, switch to another thread and type again. Return. Check the visible name, original attachment and reply destination together. Send, switch before completion and fail the first request. Preserve subsequent drafts. Keep files out of persistent storage unless a safe persistence model exists.

In the middle of a long conversation, load older messages. Measure the same visible row relative to the scroll container before and after insertion. Keep layout stable as attachments load. Use a jump to unread or latest for activity below. For duplicate messages, follow the quoted ID, fetch surrounding rows and offer return to the exact trigger. At short heights let only the history scroll and keep the send action reachable when the keyboard opens.

## Interactive scenes

Try a drag, cancel the pointer and continue moving. The camera should stop and the next drag should work. When two pointers become one, rebase the gesture. Never trap ordinary page scrolling. Provide a discoverable control alternative to gestures.

Capture initial view state by value. Pan off center, orbit, zoom and reset. Compare projected landmarks at the original size. Preserve selections and metadata. Reframe only when appropriate for a new model.

Type in a nested input and test unmodified F on the viewer separately. Compare the visible fullscreen action to the shortcut, including browser exit and rejection. Keep controls inside the fullscreen wrapper. Recheck aspect and pointer coordinates after resizing. A distinct presentation or focus mode may intentionally leave the browser windowed.
""")
put('INSTALL.md',read('INSTALL.md').replace('v2.3','v2.4').replace('This candidate has routing tests only. Prior browser scores apply to earlier releases.','See references/continuity.md inside the portable skill for messaging and 3D verification. The selector includes camera guidance only in relevant viewer contexts.'))
put('test_router.py',read('test_router.py').replace(' def test_install(self):',""" def test_continuity(self):
  for q in ['Build threaded discussions for a club','Build a direct messages app','Create a team chat workspace']:
   self.assertIn('pixel offset',route.select(q)[1])
  for q in ['Build a 3D material inspector','Create an interactive 3D preview','Repair orbit controls in a WebGL scene']:
   self.assertIn('pivot',route.select(q)[1])
  self.assertNotIn('pivot',route.select('Create a fullscreen video player')[1])
  for q in ['Explain 3D viewers','Write documentation for chats','Build a backend-only messaging API']:
   self.assertFalse(route.select(q)[0])
 def test_install(self):"""))

