import probe as p,inspect
from probe import *
s=inspect.getsource(p.insert).replace('p.keyboard.insert_text(s)','p.keyboard.type(s,delay=55)')
exec(s,vars(p))
s=inspect.getsource(p.runone).replace("m=='chat'","m=='equal'")
s=s.replace("    p.keyboard.press('Control+z');snap('undo')","""    r['undoSteps']=[]
    for i in range(14):
     p.keyboard.press('Control+z');p.wait_for_timeout(180)
     current=val(locate(p,n,'chat'));r['undoSteps'].append(current)
     if not current:break
    snap('undo')""",1)
s=s.replace("    p.keyboard.press('Control+Shift+z');snap('redo')","""    r['redoSteps']=[]
    for i in range(len(r['undoSteps'])+1):
     p.keyboard.press('Control+Shift+z');p.wait_for_timeout(180)
     current=val(locate(p,n,'chat'));r['redoSteps'].append(current)
     if current=='Draft 67.' or 'Send 54.' in current:break
    snap('redo')""",1)
exec(s,vars(p))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in cfg:
  if sys.argv[1] in n:p.runone(b,n,'equal')
 b.close()

