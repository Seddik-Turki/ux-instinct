import probe as p,inspect
from probe import *
s=inspect.getsource(p.insert).replace('p.keyboard.insert_text(s)','p.keyboard.type(s,delay=55)')
exec(s,vars(p))
s=inspect.getsource(p.runone).replace("m=='chat'","m=='typed'")
exec(s,vars(p))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in cfg:p.runone(b,n,'typed')
 b.close()
