from pathlib import Path
s=Path("retire.py").read_text(encoding='utf8')
s=s.replace("next_text='Iris 174'","""next_text='Iris 174'
def write(p,t,s):
 t.click()
 t.press('Control+Home')
 p.keyboard.type(s,delay=65)
 p.wait_for_timeout(380)""").replace("'.sent'+mode","'.typed'+mode")
exec(s)
