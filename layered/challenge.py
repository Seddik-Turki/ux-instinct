"""Small author-written routing diagnostic, separate from scored builds."""
import sys,json
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base/'release/package'))
import route
examples=[
 ('Create a 3D website','media'),
 ('Add a full screen button to the video','media'),
 ('When I go back to the orders table I lose my filters','navigation'),
 ('Let me send messages with a multiline composer','chat'),
 ('The city suggestions reappear after I dismiss them','suggestions'),
 ('I need to upload a file and be able to try again','upload'),
 ('Let people rearrange cards by dragging them','sortable'),
 ('Implement a photo carousel with a modal','gallery dialog'),
 ('Build an interactive map with a date picker','zoom calendar'),
 ('Add a login page that asks for a verification code','auth'),
 ('Make the settings tabs work with the keyboard','tabs'),
 ('Keep a draft when switching between records','edits'),
 ('Save this CSV as JSON',''),
 ('Write a blog post about chat applications',''),
 ('Fix the checkout API endpoint',''),
 ('Change the modal background color only',''),
 ('Explain how a toast notification works',''),
 ('Write unit tests for the database save method',''),
 ('Proofread our dashboard documentation',''),
 ('Update the server that sends notifications',''),
 ('Create a static site about galleries',''),
 ('Add a SQL index on the draft table',''),
 ('Implement a backend-only chat service',''),
 ('Translate the password field label to Italian','')]
rows=[]
for msg,expected in examples:
 ids,body=route.select(msg)
 ok=set(expected.split())==set(ids) and bool(expected)==bool(body)
 rows.append(dict(request=msg,expected=expected,selected=' '.join(ids),activated=bool(body),exact=ok))
out=['# Prompt routing diagnostic','','These 24 hand-written examples were selected after development to expose weak spots. They are not a sample of production traffic. An exact match requires the expected set of cards, with no guidance for negative examples. No model calls were made.','']
for yes in [True,False]:
 sub=[r for r in rows if bool(r['expected'])==yes]
 out.append(('Interactive' if yes else 'Skip')+' exact matches '+str(sum(r['exact'] for r in sub))+'/12.\n')
out+=['| Request | Expected | Delivered | Exact |','|---|---|---|---|']
for r in rows:
 out.append('| '+' | '.join([r['request'],r['expected'] or 'skip',r['selected'] or ('core' if r['activated'] else 'skip'),'yes' if r['exact'] else 'no'])+' |')
(base/'CHALLENGE.md').write_text('\n'.join(out),encoding='utf8')
print('\n'.join(out[:8]))
