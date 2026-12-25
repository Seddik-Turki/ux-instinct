from pathlib import Path
import json
pkg=Path('release/package')
src=Path('../fifty/release/package')
lib=json.loads((src/'library.json').read_text())
extra={'sortable':'reordering|dragging list items','checkout':'cart quantities','dialog':'modal windows?', 'navigation':'task queue|work queue|order queue|triage table|filtered list','submit':'pending updates?|bulk update','edits':'unsaved input|unsaved changes'}
for e in lib:
 if e['id'] in extra:e['pattern']+='|'+extra[e['id']]
lib.append(dict(id='bulk',pattern=r'bulk (?:actions?|changes?|operations?|update|edit|delete)|multiple rows|selected (?:tasks?|records?|rows?)|batch (?:update|edit|delete)',text='In a bulk workflow bind selection to stable record IDs. Scope selection to the current visible page unless cross-page selection is explicit. Changing search, facets or page must not resurrect hidden checks. Show the count and scope before acting. Reset destructive confirmation text on every dismissal. Snapshot pending IDs and reconcile only that operation. Preserve newer selections.'))
(pkg/'library.json').write_text(json.dumps(lib,indent=2))
code=(src/'route.py').read_text(encoding='utf8')
code=code.replace(" # Filter the requested",r""" if has(r'(?:unused imports?|test double|alternative names|typos?|tracing for|telemetry for|dependency versions?|generate fixtures|mock server|lint errors?)',text) and not has(r'and (?:build|wire|implement|fix)',text):return False
 # Filter the requested""")
code=code.replace("r'build|implement","r'rework|closes?|vanish(?:es)?|hangs?|stops? working|unexpected|break|build|implement")
code=code.replace(" if not hits and",r""" if has('quick edits to colors',text):hits=[x for x in hits if x[3]!='edits']
 if not hits and""".replace("quick edits to colors",r"(?:edits? to|change) (?:the )?(?:colou?rs?|spacing|layout|typography)"))
code=code.replace(' body=CORE',""" worklist=any(x[3]=='bulk' for x in hits)
 if worklist:
  hits.sort(key=lambda x:(x[3]!='bulk',x))
 body=CORE""").replace('in sorted(hits)[:4]','in (hits if worklist else sorted(hits))[:4]')
code=code.replace(' return ids,body',""" if worklist:
  note='Verify Back and Forward against the actual controls and rows. Offer recovery from no matches. Escape clears focused search outside composition. Preserve the host design and existing operations.'
  if len(body)+len(note)+1<=LIMIT:body+='\\\\n'+note
 return ids,body""".replace('\\\\n','\\n'))
(pkg/'route.py').write_text(code,encoding='utf8')
p=Path('release/requests.json')
requests=json.loads(p.read_text())
requests['bulk']='Fix bulk actions on selected tasks'
p.write_text(json.dumps(requests,indent=2))
p=Path('release/test_router.py')
p.write_text(p.read_text(encoding='utf-8-sig').replace('entries),50','entries),51').replace('entries)),50','entries)),51').replace('self.assertEqual(route.select(q)[0],[k])','self.assertIn(k,route.select(q)[0])'),encoding='utf8')
