from pathlib import Path
import sys,json,importlib.util
cases=[
(True,'Build a podcast desk where producers revise the episode summary and chat with the host.'),
(True,'Make a field journal where I can edit trip notes and message the other hikers.'),
(True,'Create a rehearsal planner. Directors write stage directions and chat with cast members.'),
(True,'Build a translation workspace. Let me rewrite subtitles and chat with the reviewer.'),
(True,'Create a workspace for each listing where agents edit the description and chat with buyers.'),
(True,'Build a recipe app with editable instructions and a family group chat.'),
(True,'Build a newsroom where I edit article text and chat to the copy desk.'),
(True,'Build a standalone HTML workspace for a nursery. For each batch edit the name, quantity and care instructions and chat about delivery.'),
(False,'Build a podcast desk where producers read the episode summary and chat with the host.'),
(False,'Make a field journal where I can edit trip notes and see the number of messages.'),
(False,'Build a chat app. Show the stage directions in a read-only sidebar.'),
(False,'Build a translation workspace. Let me rewrite subtitles and show an archived chat transcript.'),
(False,'Create a workspace for each listing where agents edit the price and chat with buyers.'),
(False,'Build a recipe app with editable instructions, without chat.'),
(False,'Build a newsroom where I can read article text and edit my chat messages.'),
(False,'Build a standalone HTML workspace for a nursery. For each batch edit the name and quantity and chat about delivery.')]
if __name__=='__main__':
 path=Path(sys.argv[1] if len(sys.argv)>1 else '../research-135/fix/route.py').resolve()
 spec=importlib.util.spec_from_file_location('candidate',path)
 module=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(module)
 rows=[]
 for i,(want,msg) in enumerate(cases):
  hint=module.hook(msg,True).get('hookSpecificOutput',{}).get('additionalContext','')
  got='focused field' in hint and 'sent message' in hint
  rows.append(dict(id=i+1,want=want,got=got,msg=msg,hint=hint))
  print(i+1,'ok' if got==want else 'MISS',len(hint),module.select(msg)[0])
 Path(sys.argv[2] if len(sys.argv)>2 else 'base.json').write_text(json.dumps(rows,indent=2))


