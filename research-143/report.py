from pathlib import Path
import json,zipfile
read=lambda n:json.loads(Path(n+'.json').read_text())
table=['| Composer | Clear value | Reset form | Replace field | Recreate field |','|---|---:|---:|---:|---:|']
for layout in ['results','isolated']:
 for notes in [False,True]:
  cells=[]
  for k in ['clear','reset','replace','recreate']:
   r=[v for v in read(layout) if v['method']==k and v['notesActive']==notes]
   assert len(r)==2
   cells.append(str(sum(v['isolated'] for v in r))+'/2')
  table.append('| '+('Separate document' if layout=='isolated' else 'Shared document')+(' with notes' if notes else ' alone')+' | '+' | '.join(cells)+' |')
tests=read('comparison')
for label,rr in tests.items():
 assert all(r['pass']==(label=='repair') for k,r in rr.items() if k in ['keys','browser'])
 assert all(r['pass'] for k,r in rr.items() if k in ['interrupt','sequential'])
after=read('origin-recovery')
assert after['queue']['protected'] and after['journey']['reopen'] and after['trial']['pass']
btn=read('button-results')
assert btn['before']['formBlocked'] and not btn['before']['pass'] and btn['after']['pass'] and btn['queue']['protected'] and btn['interrupt']['pass']
assert len(read('visual'))==6 and all(r['identical'] for r in read('visual'))
Path('README.md').write_text("""# Message history and delivery diagnostics

These are separate local copies. No generated file in 139 or 142 changed. Run the HTML examples on a local origin with separate storage. The synthetic apps share storage keys with their originals. The scripts use isolated Edge contexts, an offline synthetic origin and adjacent studies.

## Composer history

Send Signal 419, insert Iris 174 as one edit, undo twice and redo once. The old message should remain in the transcript once. The new draft should return. With a prior care edit, also require the second Undo to leave it in place and the subsequent Undo in notes to preserve chat. Each cell counts keyboard shortcuts and native browser commands on Edge """+read('results')[0]['version']+""". These two checks are correlated.

"""+'\n'.join(table)+"""

Clearing the field or resetting the form revived two copies of the old text in the composer. Replacing the field after success fixed the isolated chat case. With another edit in the same document, Undo could still reach that other field. A separate document plus a fresh field passed both checks. This is a diagnostic of plain text controls in one browser engine.

## Repairs

* Glasshouse-repair.html derives from study 139, Astra run one assisted. Replace the matching field after commit, restore focus and reconnect input handlers. Both chat histories, sequential editing and the interrupted send passed. This app uses a separate care dialog.
* Glasshouse-origin.html derives from study 142, Sol run two revised. In the embedded document the parent message came from the expected source and origin but location.origin was null. Use the effective origin for the child check and the reply target. Preserve source and token checks. Offline send, reconnect, draft recovery and closing mid-queue passed.
* Glasshouse-button.html derives from study 142, Sol run one revised. Edge blocked form submission in a scripts-only sandbox. Use a direct button click with the same message handler. Sandbox unchanged. Send, chat history, reconnect and closing mid-queue passed. This change does not resolve the dock covering the estimate.

Opening screenshots were byte-identical before and after each repair at widths of 390 and 1280. That does not verify every state, the preferences of designers or other browsers. None of these manual repairs counts toward the model results.

Run native.py, isolated.py, repair.py, demo_check.py, origin_repair.py, button_repair.py, visual.py then report.py in the original workspace. The HTML files are self-contained.
""",encoding='utf8')
with zipfile.ZipFile('Delivery-143.zip','w',8) as z:
 for p in Path('.').iterdir():
  if p.is_file() and p.suffix in ('.py','.json','.md','.html'):z.write(p)
 z.write('../research-142/origin.json','origin-before.json')
assert not zipfile.ZipFile('Delivery-143.zip').testzip()
print(*table,sep='\n')
