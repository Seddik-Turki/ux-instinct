from pathlib import Path
src=Path('../research-491')
for f in ['steps.py','verify.py','ballot_test.py','failures.json']:
 s=(src/f).read_text(encoding='utf8').replace('491','498').replace('==110','==16').replace('Specs after Undo · Close specs first','Slider first').replace('after.start','scene.start').replace('before.saved','text.reopen')
 Path(f).write_text(s,encoding='utf8')
s=(src/'comparison.py').read_text(encoding='utf8').replace('491','498')
s=s[:s.index('import edit_score')]+"""from scoring import *
import render449,base64
def gallery_pair(f,page):
 return inspect(f,'text')[0]|inspect(f,'scene')[0]
"""+s[s.index('def arms'):]
s=s[:s.index(' screen=')]+""" screen=''
 for m,label in modes.items():
  screen+='<optgroup label="'+label+'">'+''.join(f'<option value="{m}.{k}">{title(k,t)}</option>' for k,t in order(m))+'</optgroup>'
"""+s[s.index(" (lab/'visual.html')"):]
s=s.replace('+chat.options()+press_score.options()+doors.options()','').replace('Try editing the synopsis, chatting with the printer and adjusting a flap. Use Replay tests for the recorded interruptions.', 'Type in the synopsis and adjust the first flap with the arrow keys. Try Undo and Redo in each control. Replay tests shows both orders.').replace('Round 498 · Print studio','Round 498 · Keyboard editing')
Path('comparison.py').write_text(s,encoding='utf8')

