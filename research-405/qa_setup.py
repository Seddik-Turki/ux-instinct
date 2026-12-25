from pathlib import Path
old=Path('../research-404')
for f in ['steps.py','allFull.py','ballot_test.py','live_tab.py','visual.js']:
 s=(old/f).read_text(encoding='utf8')
 if f in ['allFull.py','live_tab.py']:s='from trials import *\n'+s
 s=s.replace('404/','405/').replace('404/Review','405/Review').replace("'404'+'/Review'","'405'+'/Review'").replace('Rationale only','Close during drag').replace('intro.local','close.start').replace('layout.390','return.reload')
 Path(f).write_text(s,encoding='utf8')
Path('failures.json').write_text('{}')

