from template import *
from states import add_states,replay
from collections import defaultdict
tasks={509:'Start a draft, switch rooms and return. Send it and test undo in a new draft.',515:'Adjust each wing, try the arrow keys, then Undo. Edit a scene description and switch productions.',516:'Send a message, try a second draft and switch rooms. Use Link tab to compare drafts.'}
def build(number,baseline):
 grouped=defaultdict(dict);proof=[];records=[]
 for n,run,model,arm,file,r in jobs():
  if arm not in (baseline,'nudge') or not r['valid']:continue
  grouped[n,run,model][arm]=file
 for i in range(4):
  for offset,n in enumerate(names):
   j=(i+offset)%4
   run='show'+str(j//2+1)
   model=['gpt-6.3-astra','gpt-6.2-sol'][j%2]
   group=grouped[n,run,model]
   if set(group)!={baseline,'nudge'}:raise ValueError(f'Incomplete matched pair {n} {run} {model}')
   k=f'trial{number}-{n}-{j}'
   row=dict(id=k,label=names[n]+' · '+str(i+1),task=tasks[n],model=model,apps=[],samples=[{},{}],tests=[{},{}])
   for side,arm in enumerate([baseline,'nudge']):
    file=group[arm];a=render(file);row['apps'].append(a)
    add_states(row,n,side,file)
    for ix,(w,h) in enumerate(sizes,1):
     f=here/'frames'/f'{n}-{file.stem}-{w}.jpg'
     t=read(f.with_suffix('.json'))
     assert t['encoding']=='UTF-8' and sha(a.encode())==t['app'] and sha(f.read_bytes())==t['image'] and t['stats'][:2]==[w,h]
     if t['errors'] or not t['stats'][3]:print('inspect',f.name,t['stats'],len(t['errors']))
     row['samples'][side]['view.'+str(ix)]=base64.b64encode(f.read_bytes()).decode()
     row['tests'][side]['view.'+str(ix)]=f'{w} × {h}'
     proof.append([k,side,ix,t['image']])
   records.append(row)
 assert len(records)==12 and len(proof)==72
 out=folder(number)
 page=assemble(records,number,'Opening designs' if number==518 else 'Revision designs','Skill' if number==518 else 'New revision')
 (out/'frames.json').write_text(json.dumps(proof))
 (out/'Review.html').write_text(replay(page),encoding='utf8')
 print(number,len(records),len(page))
if __name__=='__main__':
 build(518,'control')
 build(519,'prior')
