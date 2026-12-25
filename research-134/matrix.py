from pathlib import Path
import json,sys,importlib.util
prev=Path('../research-120/release/package/route.py')
def load(p):
 spec=importlib.util.spec_from_file_location('router',p)
 r=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(r)
 return r
q=Path('../research-122/brief.txt').read_text().strip()
cases=[
 (1,q),
 (1,q.replace('the title, yield and method','recipes')),
 (1,q.replace('the title, yield and method','the method')),
 (1,q.replace('the title, yield and method','the cooking instructions')),
 (1,q.replace('the title, yield and method','the title, prep time, servings and preparation steps')),
 (1,'Build a recipe library with editable cooking steps and a team chat.'),
 (1,'Build a collaborative cookbook. Chefs revise the directions for each dish and chat with each other.'),
 (1,'Build a repair workshop. Edit the part number, task name and instructions. Include a project chat.'),
 (1,'Build a course studio with lesson title and body editing and student chat.'),
 (1,'Build a project page. Edit the title, due date and description and chat with the team.'),
 (1,'Create a story planner. Writers edit the title, logline, genre, and synopsis. Include a team chat.'),
 (1,'Build a book club workspace. Edit the author, title and review text, and chat about the book.'),
 (1,'Build a project workspace with chat where you can edit instructions.'),
 (1,'Create a newsroom with a team chat. Editors revise the headline and article body.'),
 (1,'Create a cookbook. Let me write the ingredients and instructions for a dish, and chat with family.'),
 (1,'Create a class workspace. Edit the date, subject, and notes. Include a class chat.'),
 (0,q.replace('the title, yield and method','the yield')),
 (0,q.replace('edit the title, yield and method','read the title, yield and method')),
 (0,'Build a recipe viewer with a chat room and a button to scale ingredient quantities.'),
 (0,'Build a settings panel with editable payment method and support chat.'),
 (0,'Build a dispatch console where drivers edit the delivery method and chat.'),
 (0,'Build a map editor where I can edit directions to a location and chat.'),
 (0,'Create a chat app. Allow editing a message title and body.'),
 (0,'Build a team chat. Let members edit a profile bio and description.'),
 (0,'Build a recipe newsletter landing page with screenshots of chat and editable instructions.'),
 (0,'Build a chat app where users edit message body text.'),
 (0,'Build an article reader. Display the body and edit the title only. Include chat.'),
 (0,'Build a project with chat. Edit the title and read the existing project description.'),
 (0,'Build a cookbook with chat. Edit the recipe title and yield only. Show directions.'),
 (0,'Make a task app with chat. Edit title, date, category and priority.'),
 (0,'Build a class chat with a read-only list of instructions.'),
 (0,'Build a document editor with the team chat turned off.')]
def run(mod,inputs):
 rows=[]
 for i,(want,msg) in enumerate(inputs):
  h=mod.guidance(msg,True)
  rows.append(dict(want=want,active='Scope undo and redo to the focused field' in h,msg=msg,topics=mod.plan(msg)[0],length=len(h)))
 return rows
if __name__=='__main__':
 rows=run(load(prev),cases)
 dest=Path('before.json')
 if not dest.exists():dest.write_text(json.dumps(rows,indent=2))
 for i,x in enumerate(rows):
  if x['want']!=x['active']:print(i,x['topics'])
 print('Correct',sum(r['want']==r['active'] for r in rows),len(rows))

