"""Unseen examples for a fixed release. No model calls."""
from pathlib import Path
import sys,hashlib
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base/'release/package'))
import route
cases=[
 ('Build a product gallery with a lightbox','gallery media'),
 ('Make the date picker work on mobile','calendar'),
 ('Finish our email verification code screen','auth'),
 ('My unsent message disappears when I reopen the conversation','chat'),
 ('Keep the right item highlighted after returning to the results page','navigation'),
 ('Make a 3D viewer for shoes','media'),
 ('Let users pick multiple files and drag them into a dropzone','upload'),
 ('Improve keyboard access to a horizontal tab strip','tabs'),
 ('When I press Esc the second popup should disappear','dialog'),
 ('Fix the address suggestions so they stay closed','suggestions'),
 ('Add a quantity stepper to the shopping cart','checkout'),
 ('Provide an alternative to dragging list rows','sortable'),
 ('Summarize the chat log for my manager',''),
 ('Change only the color of the checkout button',''),
 ('Use CSS only for this dialog',''),
 ('Translate the login form into Spanish',''),
 ('Add a migration to store notifications',''),
 ('Write docs for the file picker component',''),
 ('How do I enable fullscreen in my browser?',''),
 ('Create a Python parser for dates',''),
 ('Calculate the median checkout time from this spreadsheet',''),
 ('Fix a backend-only issue with a calendar widget',''),
 ('Rename the toast component file without changing behavior',''),
 ('Proofread a guide to shopping cart recovery','')]
rows=[]
for q,w in cases:
 names,text=route.select(q)
 rows.append((q,w,' '.join(names) or ('core' if text else ''),set(names)==set(w.split()) and bool(w)==bool(text)))
a,b=rows[:12],rows[12:]
lines=['# Additional routing check','','Written after the release rules were fixed. Author-selected, English only, no model calls. The desired topics are human judgments. Small counts do not estimate production rates.','']
for f in ['route.py','library.json']:
 lines.append(f+' SHA-256 '+hashlib.sha256((base/'release/package'/f).read_bytes()).hexdigest()+'\n')
lines.extend(['Exact interactive matches '+str(sum(r[-1] for r in a))+'/12. Correct skips '+str(sum(r[-1] for r in b))+'/12.','','| Prompt | Desired | Actual |','|---|---|---|'])
for q,w,s,ok in rows:lines.append('| '+q+' | '+(w or 'skip')+' | '+(s or 'skip')+' |')
(base/'HOLDOUT.md').write_text('\n'.join(lines),encoding='utf8')
print(lines[6])
print([r for r in rows if not r[-1]])
