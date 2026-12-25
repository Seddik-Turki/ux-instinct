from pathlib import Path
for file in ['compare.py','check_sequence.py','ballot_test.py','live.py','replay.js','replay.html']:
 s=Path('../research-152',file).read_text(encoding='utf8').replace('152','164')
 if file=='compare.py':
  s=s[:s.index('   task=')]+"""   task='Choose the kiln from the list. Tap Right once and undo. Start a new drag on the kiln, press Escape before releasing, then redo the original move. Repeat with a completed drag. What did Redo restore?'
"""+s[s.index('   rows.append'):]
  s=s.replace("build('Review','control','nudge')","build('Review','control','nudge')\nbuild('Revision','prior','nudge')")
  s=s.replace('For the separate drag test the optional interruption buttons move focus to a temporary frame or release an actual pointer capture.', 'For the focus test, press Interrupt drag before dragging. Undo is Ctrl+Z. Redo is Ctrl+Shift+Z. Restart the pair between tests.')
 if file=='check_sequence.py':
  s=s.replace("['swap','frame','key']","['escape','blur','commit']").replace('range(6)','range(8)').replace("mode=='swap'","mode=='escape'").replace('==288','==768')
 if file in ['ballot_test.py','check_sequence.py']:s=s.replace("['Review']","['Review','Revision']")
 if file=='replay.html':
  s=s[:s.index('<option')]+"""<option value="escape">Cancel with Escape</option><option value="blur">Lose focus</option><option value="commit">Finish the drag</option>"""+s[s.index('</select>'):]
  s=s.replace(' X / Z gives both floor coordinates.','')
 if file=='replay.js':
  s=s[:s.index(' const actions=')]+""" const actions=['Start','Tap Right','Undo','Drag left',mode==='commit'?'Release':mode==='blur'?'Focus lost and released':'Escape and release','Redo','Undo','Redo again']
 $('story').textContent=mode==='commit'?'A completed drag replaces the redo path. Redo should leave the new position intact.':'First verify that Undo returned the kiln to its starting point. Cancelling a drag should keep the original arrow move available for Redo.'
 $('metric1').textContent='Kiln X'
 $('metric2').textContent='Kiln Z'
"""+s[s.index("  $('move')"):]
  s=s.replace(' / 6',' / 8').replace('step===5','step===7').replace('%6','%8')
 Path(file).write_text(s,encoding='utf8')

