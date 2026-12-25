from pathlib import Path
import json,sys,importlib.util
q=Path('../research-139/brief.txt').read_text().strip()
cases=[
 (True,False,q),
 (True,False,q.replace('botanical illustration','botanical sketch')),
 (True,False,q.replace('batch','plot')),
 (True,False,'Build a publishing studio. For each chapter edit the title and body and chat with the author. Include a cover illustration for each chapter.'),
 (True,False,'Create an app for gardeners. In each batch edit the quantity and care instructions and chat with the team.'),
 (True,False,'Make a kitchen notebook where I edit recipes and chat with friends. Add a small illustration beside the recipe.'),
 (True,False,'Build a log for ceramic artists. For each batch edit notes and chat with your teammates.'),
 (False,True,'Build a dashboard for batch editing the quantity of selected items.'),
 (False,True,'Build a stockroom where users can batch edit the name and quantity of selected records.'),
 (False,True,'Build a job tracker with batch actions. For each batch edit the name and quantity.'),
 (False,False,'Create an illustration of a workspace where writers edit notes and chat.'),
 (False,False,'Draw a botanical illustration of an app where users edit notes and chat.'),
 (False,False,'Build a landing page with an illustration of a studio where editors edit notes and chat.'),
 (False,False,'Create a studio with a read-only illustration of how to edit notes and chat.'),
 (False,False,'Build a field journal. Include a cover illustration for each notebook. Edit the notebook title and chat with the class.'),
 (False,False,'Build a writing app. Edit the instructions and include an illustration of a chat window. No chat.')]
def evaluate(path,filename):
 spec=importlib.util.spec_from_file_location('route',path)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 rows=[]
 for i,(pair,bulk,text) in enumerate(cases):
  h=mod.hook(text,True).get('hookSpecificOutput',{}).get('additionalContext','')
  topics=mod.select(text)[0]
  active='focused field' in h and 'sent message' in h
  ok=active==pair and ('bulk' in topics)==bulk
  rows.append(dict(prompt=text,want=[pair,bulk],hook=h,topics=topics,passTest=ok))
  if not ok:print(i+1,topics,active)
 Path(filename).write_text(json.dumps(rows,indent=2))
if __name__=='__main__':evaluate(Path(sys.argv[1]),sys.argv[2])

