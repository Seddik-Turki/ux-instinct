from pathlib import Path
for name in ['steps_test.py','ballot_test.py','live_tab.py','allFull.py']:
 s=(Path('../research-355')/name).read_text(encoding='utf8').replace('355','362')
 if name=='steps_test.py':
  s=s[:s.index('for w in [')]+ 'for w in steps:'+s[s.index(chr(10)+'    p.select_option'): ]
  s=s.replace("'first'","'shared'").replace("'second'","'sent'").replace('from check import describe','from handoff_gallery import describe').replace('f=out/(version','f=lab/(version').replace("if not p.locator('#photo').get_attribute('src'):","if not p.locator('#photo').get_attribute('src'):\n      raise AssertionError(w)")
 if name!='ballot_test.py':s=s.replace('from workflow import *','from handoff_gallery import *')
 Path(name).write_text(s,encoding='utf8')

