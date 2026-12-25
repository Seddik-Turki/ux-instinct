"""Explore a single ordinary undo/redo without assuming an undo unit."""
from pathlib import Path
s=Path('retire.py').read_text(encoding='utf8')
s=s.replace("next_text='Iris 174'","""next_text='Iris 174'
def write(p,t,s):
 t.click()
 t.press('Control+Home')
 p.keyboard.type(s,delay=65)
 p.wait_for_timeout(380)""").replace("'.sent'+mode","'.round'+mode")
s=s.replace(" r['undo2']=command(m)","").replace("r['sent']==r['undo1']==r['undo2']==[marker+a,'']","""r['sent']==[marker+a,''] and r['undo1'][0]==marker+a and next_text.startswith(r['undo1'][1]) and r['undo1'][1]!=next_text""")
s=s.replace("r['undoNote']==[a,next_text]","r['undoNote'][1]==next_text and r['undoNote'][0].endswith(a) and r['undoNote'][0]!=marker+a")
exec(s)
