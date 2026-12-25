from check import *
checks=[
 (True,'Make a volunteer planner where I edit briefing notes and message other volunteers.'),
 (True,'Build a media desk where we revise the subtitles and chat with the producer.'),
 (True,'Build a film workspace where editors update stage directions and chat with the cast.'),
 (True,'Make a standalone HTML pottery workspace. For each batch edit the title, quantity and firing instructions and chat with the kiln operator.'),
 (False,'Create a workspace where I edit the subtitle color and chat with the producer.'),
 (False,'Create a workspace where I edit stage directions and view chat statistics.'),
 (False,'Build a media desk where we read the subtitles and chat with the producer.'),
 (False,'Build a planner where I edit titles and message volunteers.')]
for n in [134,137]:
 path=Path('../research-'+str(n)+'/release/package/route.py').resolve()
 spec=importlib.util.spec_from_file_location('r'+str(n),path)
 module=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(module)
 rows=[]
 for i,(want,msg) in enumerate(checks):
  h=module.guidance(msg,True)
  got='focused field' in h and 'sent message' in h
  rows.append([want,got,msg,h])
 print(n,[i+1 for i,(want,got,*_) in enumerate(rows) if want!=got])
 Path('second'+str(n)+'.json').write_text(json.dumps(rows,indent=2))
