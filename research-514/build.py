from fix import patch
titles=[state+' · '+w for state in ['Opening','Arrow key'] for w in ['1280 × 860','390 × 844','320 × 640','680 × 360']]
from pathlib import Path
import json,re,hashlib,base64
sha=lambda b:hashlib.sha256(b).hexdigest()
apps={};proof=[]
for rnd,name,task in [(491,'Leafpress','Tab to a flap slider. Adjust it with the arrow keys and check whether you can see the result.')]:
 d=Path('../research-'+str(rnd))
 raw=(d/'Review.html').read_bytes()
 assert sha(raw)==json.loads((d/'verified.json').read_text())['Review']['sha']
 h=raw.decode('utf8').replace('\r\n','\n')
 rows=json.JSONDecoder().raw_decode(h.split('const records=',1)[1])[0]
 assert len(rows)==4 and sorted(x['model'] for x in rows)==['gpt-6.2-sol']*2+['gpt-6.3-astra']*2
 for i,row in enumerate(rows):
  orig=row['apps'][1]
  row['apps']=[orig,patch(row['id'].split('fold491-')[1],orig)]
  row['id']='visual514-'+row['id'];row['task']=task
  row['label']=name+' · '+str(i+1)
  for side in range(2):
   samples={}
   n=row['id'].split('fold'+str(rnd)+'-')[1]+'-prior'
   for w,(width,state) in enumerate([(width,state) for state in ('start','leftView') for width in (1280,390,320,680)],1):
    p=Path('frames' if side else '../research-512/frames')/f'{n}-{width}.json'
    trace=json.loads(p.read_text())
    assert not trace['errors']
    assert trace['source']==sha((Path('frames' if side else '../research-488/outputs')/(n+'.html')).read_bytes())
    data=p.with_suffix('.'+state+'.jpg').read_bytes()
    assert sha(data)==trace[state]
    samples['view.'+str(w)]=base64.b64encode(data).decode()
    proof.append([row['id'],side,w,sha(data)])
   row['samples'][side]=samples
   row['tests'][side]={k:t for k,t in zip(samples,titles)}
  apps[rnd,i]=row
records=list(apps.values())
h=Path('../research-504/Review.html').read_text(encoding='utf8')
s=h.split('const records=',1)[0]+'const records=__ROWS__;\n'+h.split('const records=',1)[1].split('\n',1)[1]
s=s.replace('504-Review-v1','514-Review-v1').replace('Round 504 · Towpath','Round 514 · Leafpress keyboard review').replace('round504-','round514-')
s=s.replace('<details>',Path('stage.html').read_text(encoding='utf8')+'<details>',1)
s=s.replace("function load(){releaseLinks();","function loadLive(){releaseLinks();").replace("$('reset').onclick=load;","")
s=s.replace("function vote(){","""function vote(){
 $('nextDesign').disabled=!ballots.some((v,i)=>i!==index&&!v.design);
 $('nextDesign').textContent=$('nextDesign').disabled?'No other unrated designs':'Next design';""")
opts='<optgroup label="Leafpress">'+''.join(f'<option value="view.{w}">{title}</option>' for title,w in [(v,i+1) for i,v in enumerate(titles)])+'</optgroup>'
s=s[:s.index('<optgroup')]+opts+s[s.index('</select>',s.index('<optgroup')):]
assert s.count('\nload()\n')==1
s=s.replace('\nload()\n','\n'+Path('stage.js').read_text(encoding='utf8')+'\n').replace('Replay tests','Flap views').replace('Replay shows native tabs. 1 and 2 are the original tabs. 3 is a fresh visit.','')
s=s.replace("ballots.filter(x=>x.design&&x.behavior).length+' complete pairs out of '+records.length", "ballots.filter(x=>x.design).length+' of '+records.length+' designs rated · '+ballots.filter(x=>x.behavior).length+' interactions rated'")
s=s.replace("No other unrated designs","Last design")
s=s.replace('Skill on ','Layout change on ').replace('Leafpress keyboard review','Landscape layout').replace('<button id="both">','<button id="land" aria-pressed="false" title="Limit the live app to 680 by 360 pixels">Landscape</button><button id="both">')
assert 'function loadLive()' in s and 'id="first"' in s
Path('Review.html').write_text(s.replace('__ROWS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
Path('frames.json').write_text(json.dumps(proof))
print(len(records),len(proof),Path('Review.html').stat().st_size)

