import json
from pathlib import Path
data=json.loads(Path('previous/library.json').read_text())
by={e['id']:e for e in data}
by['dialog']['pattern']+=r'|(?:cart|basket|modal|checkout) (?:drawer|sidebar)'
by['dialog']['text']='For a blocking drawer or modal, focus inside on open, contain Tab both ways and restore opener on close, including existing Escape handlers. Only dismiss the top layer. Protect unsaved edits. Make choices keyboard operable.'
by['checkout']['pattern']+=r'|cart (?:drawer|sidebar|items?)'
by['checkout']['text']='Retain cart quantities through reload and Back. Enforce bounds and update totals. After row replacement restore focus to the same item and action, including keyboard activation. Recheck stock and previous submissions before retrying. Never persist payment secrets.'
by['undo']['pattern']+=r'|(?:remove|removing) (?:a |an )?(?:product|item|row)|(?:cart|basket) (?:drawer|sidebar|items?)'
by['undo']['text']='For reversible removal including decrement to zero, remove immediately and offer visible keyboard Undo outside rerendered rows. Capture item, units and index before mutation from stable state. Restore once with focus. Invalidate stale undo after checkout. Confirm irreversible actions.'
by['feed']['pattern']+=r'|busy (?:chat|room)|(?:earlier|older|incoming|new) messages|chat history|chat (?:room|feed|timeline)'
by['editor']['text']+=' Capture selection before a dialog steals focus. Restore the range and editing focus on dismissal.'
by['media']['text']='On a focused viewer F toggles fullscreen. Make the surface focusable by keyboard and pointer. Ignore editable targets, modifiers, repeats, IME and handled events. Keep exit reachable inside fullscreen and clear of controls. Sync state on fullscreenchange. Preserve editor F for framing.'
for folder in ['release/package','release/ux-instinct/scripts']:
 Path(folder,'library.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
s=Path('generate.py').read_text(encoding='utf-8-sig').replace('import route\n','import route\nfrom previous import route as old\n').replace('else route.prepare(base)','else (old if mode=="v1" else route).prepare(base)').replace('topics=route.select(raw)','topics=(old if mode=="v1" else route).select(raw)')
Path('generate.py').write_text(s,encoding='utf8')

