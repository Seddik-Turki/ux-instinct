"""Build the shipping edition from the preserved experimental router."""
from pathlib import Path
import json,shutil
base=Path(__file__).resolve().parent
dest=base/'release';dest.mkdir(exist_ok=True)
src=base/'package'
(dest/'package').mkdir(exist_ok=True)
entries=json.loads((src/'library.json').read_text(encoding='utf8'))
by_id={x['id']:x for x in entries}
by_id['media']['pattern']+='|3d (?:website|site|viewer|experience|product viewer)|full.screen|model viewer'
by_id['tabs']['pattern']+='|horizontal tabs|vertical tabs|settings tabs'
by_id['upload']['pattern']+='|upload a file|file uploader'
by_id['auth']['pattern']+='|login page|sign.in page'
by_id['navigation']['pattern']+='|(?:lost|lose|restore|preserve|reset) (?:my |the )?filters?|(?:data|orders|results) table'
by_id['suggestions']['pattern']+='|suggestions? (?:reappear|return|persist)|(?:city|address|query) suggestions'
by_id['sortable']['pattern']+='|rearrange|dragging (?:cards|items|rows)'
short=[
'Restore shareable filters, page, focus and scroll on Back. Use mixed state for partial selection and clear hidden selections on filter changes.',
'Keep drafts per record across navigation. Isolate late saves, coalesce repeats, reconcile uncertain commits and preserve failed input for retry.',
'F toggles fullscreen only on a focused media surface. Ignore edits, modifiers, IME and repeat. Preserve editor F and sync fullscreen exits.',
'Enter sends nonblank chat, Shift+Enter adds a line, composition never sends. Retain failed and newer drafts separately.',
'Contain focus, Escape closes only the top dialog, restore trigger focus and avoid discarding edits.',
'Use roving focus. Wrap enabled tabs with arrows. Support Home/End. Keep selection and panel synchronized.',
'Arrows navigate, Enter commits outside IME, Escape closes without clearing text. Ignore stale or dismissed suggestions.',
'Support pick and drop equally. Allow same-file reselection, per-file cancel and retry. Ignore late progress.',
'Provide non-drag alternatives. Preserve focus and restore order on drag cancellation.',
'Offer buttons and focused arrows. Avoid capturing text keys. Pause motion and restore focus.',
'Separate date focus from selection. Support arrows, handle month bounds and cancel without changing values.',
'Preserve non-secret progress and quantities. Recheck totals and prior orders before retry.',
'Support keyboard opening, arrows and Escape. Return focus. Keep native text menus.',
'Offer zoom/reset alternatives. Protect page scrolling. Cancel gestures cleanly.',
'Announce feedback without focus theft. Keep recovery accessible after dismissal.',
'Allow paste and autofill. Preserve password caret, never persist secrets in drafts.'
]
assert len(entries)==len(short)
for e,s in zip(entries,short):e['short']=s
(dest/'package/library.json').write_text(json.dumps(entries,indent=2),encoding='utf8')
code=(src/'route.py').read_text(encoding='utf8')
guard=r""" # Ignore writing, explanation, styling and service work with incidental UI terms.
 if re.search(r'\b(?:explain|write (?:an? )?(?:blog|post|article|essay|unit tests?)|colou?r only|api endpoint|sql index|database|server that|save (?:this |the )?(?:csv|json|xml) as)\b',text) and not re.search(r'\b(?:frontend|web ui|client.side|user interface)\b',text):return [],''
"""
code=code.replace(' hits=[]',guard+' hits=[]')
code=code.replace("ids=[];body=CORE","""ids=[];body=CORE
 top=sorted(hits)[:3]
 if len(CORE)+sum(1+len(x[3]) for x in top)>LIMIT:
  briefs={e['id']:e['short'] for e in entries}
  hits=[(a,b,k,briefs[k]) for a,b,k,_ in top]""")
(dest/'package/route.py').write_text(code,encoding='utf8')
for name in ['install.py','test_router.py']:shutil.copyfile(base/name,dest/name)


