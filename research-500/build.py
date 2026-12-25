from pathlib import Path
src=Path('../research-498')
for k in ['comparison.py','steps.py','ballot_test.py','verify.py','visual.js','failures.json']:
 s=(src/k).read_text(encoding='utf8').replace('498','500').replace('==16','==18')
 if k=='comparison.py':
  s=s.replace("inspect(f,'text')[0]|inspect(f,'scene')[0]","inspect(f,'escape')[0]|inspect(f,'away')[0]").replace('{title(k,t)}</option>\' for k,t in order(m)','{stages[k]}</option>\' for k in stages').replace('Keyboard editing','Cancel a drag').replace('Type in the synopsis and adjust the first flap with the arrow keys. Try Undo and Redo in each control. Replay tests shows both orders.', 'Move the second flap with the arrow keys and undo it. Drag the first flap, press Escape and release. Can you still redo the earlier edit?')
 if k=='steps.py':s=s.replace('Slider first','Switch tabs').replace('scene.start','away.start').replace('text.reopen','escape.reopen')
 Path(k).write_text(s,encoding='utf8')

