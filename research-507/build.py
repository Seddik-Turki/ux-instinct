from pathlib import Path
import json,re,hashlib,base64
sha=lambda b:hashlib.sha256(b).hexdigest()
apps={};proof=[]
for rnd,name,task in [(491,'Leafpress','Edit a synopsis and adjust a flap with the arrow keys. Try Undo in each control.'),(497,'Halftone','Write and send a message. Start a second draft and try Undo and Redo.'),(504,'Towpath','Switch rooms while drafting. Use Link tab to check the draft in a second view.')]:
 d=Path('../research-'+str(rnd))
 raw=(d/'Review.html').read_bytes()
 assert sha(raw)==json.loads((d/'verified.json').read_text())['Review']['sha']
 h=raw.decode('utf8').replace('\r\n','\n')
 rows=json.JSONDecoder().raw_decode(h.split('const records=',1)[1])[0]
 assert len(rows)==4 and sorted(x['model'] for x in rows)==['gpt-6.2-sol']*2+['gpt-6.3-astra']*2
 for i,row in enumerate(rows):
  row['id']='visual507-'+row['id'];row['task']=task
  row['label']=name+' · '+str(i+1)
  for side in range(2):
   samples={}
   for w in [1280,680,390]:
    k=('screen.' if rnd==491 else 'layout.')+str(w)
    b=row['samples'][side][k];samples['view.'+str(w)]=b
    proof.append([row['id'],side,w,sha(base64.b64decode(b))])
   row['samples'][side]=samples
   row['tests'][side]={k:k.split('.')[1]+' × 860 px' for k in samples}
  apps[rnd,i]=row
records=[apps[rnd,(i+j)%4] for i in range(4) for j,rnd in enumerate([504,491,497])]
s=h.split('const records=',1)[0]+'const records=__ROWS__;\n'+h.split('const records=',1)[1].split('\n',1)[1]
s=s.replace('504-Review-v1','507-Review-v1').replace('Round 504 · Towpath','Round 507 · Visual design').replace('round504-','round507-')
s=s.replace('<details>',Path('stage.html').read_text(encoding='utf8')+'<details>',1)
s=s.replace("function load(){releaseLinks();","function loadLive(){releaseLinks();").replace("$('reset').onclick=load;","")
s=s.replace("function vote(){","""function vote(){
 $('nextDesign').disabled=!ballots.some((v,i)=>i!==index&&!v.design);
 $('nextDesign').textContent=$('nextDesign').disabled?'No other unrated designs':'Next design';""")
opts='<optgroup label="Opening layout">'+''.join(f'<option value="view.{w}">{title}</option>' for title,w in [('Desktop',1280),('Split',680),('Phone',390)])+'</optgroup>'
s=s[:s.index('<optgroup')]+opts+s[s.index('</select>',s.index('<optgroup')):]
assert s.count('\nload()\n')==1
s=s.replace('\nload()\n','\n'+Path('stage.js').read_text(encoding='utf8')+'\n').replace('Replay tests','Opening views').replace('Replay shows native tabs. 1 and 2 are the original tabs. 3 is a fresh visit.','')
s=s.replace("ballots.filter(x=>x.design&&x.behavior).length+' complete pairs out of '+records.length", "ballots.filter(x=>x.design).length+' of '+records.length+' designs rated · '+ballots.filter(x=>x.behavior).length+' interactions rated'")
s=s.replace("No other unrated designs","Last design")
assert 'function loadLive()' in s and 'id="first"' in s
Path('Review.html').write_text(s.replace('__ROWS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
Path('frames.json').write_text(json.dumps(proof))
print(len(records),len(proof),Path('Review.html').stat().st_size)

