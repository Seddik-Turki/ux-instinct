from patches import one,two
from pathlib import Path
import json,re,hashlib,base64
sha=lambda b:hashlib.sha256(b).hexdigest()
apps={};proof=[]
for rnd,name,task in [(504,'Towpath','Resize the live view after writing several lines. Compare the draft, conversation and Send action.')]:
 d=Path('../research-'+str(rnd))
 raw=(d/'Review.html').read_bytes()
 assert sha(raw)==json.loads((d/'verified.json').read_text())['Review']['sha']
 h=raw.decode('utf8').replace('\r\n','\n')
 rows=json.JSONDecoder().raw_decode(h.split('const records=',1)[1])[0]
 assert len(rows)==4 and sorted(x['model'] for x in rows)==['gpt-6.2-sol']*2+['gpt-6.3-astra']*2
 for i,row in enumerate(x for x in rows if x['model'].endswith('sol')):
  original=row['apps'][1]
  css=one if 'show1-' in row['id'] else two
  assert '</style>' in original
  row['apps']=[original,original.replace('</style>',css+'</style>',1)]
  row['id']='visual511-'+row['id'];row['task']=task
  row['label']=name+' · '+str(i+1)
  for side in range(2):
   samples={}
   n=row['id'].split('fold'+str(rnd)+'-')[1]+'-nudge'
   p=Path('frames' if side else '../research-510/frames')/(str(rnd)+'-'+n+'.json')
   trace=json.loads(p.read_text())
   assert trace['source']==sha(((Path('frames') if side else d/'outputs')/(n+'.html')).read_bytes())
   for w,state in enumerate(['start','short','wide','return'],1):
    data=p.with_suffix('.'+state+'.jpg').read_bytes()
    assert sha(data)==trace[state]['image']
    samples['view.'+str(w)]=base64.b64encode(data).decode()
    proof.append([row['id'],side,w,sha(data)])
   row['samples'][side]=samples
   row['tests'][side]={k:dict(zip(['view.1','view.2','view.3','view.4'],['Draft · 390 × 844','Short · 390 × 430','Wide · 680 × 360','Return · 390 × 844']))[k] for k in samples}
  apps[rnd,i]=row
records=list(apps.values())
s=h.split('const records=',1)[0]+'const records=__ROWS__;\n'+h.split('const records=',1)[1].split('\n',1)[1]
s=s.replace('504-Review-v1','511-Review-v1').replace('Round 504 · Towpath','Round 511 · Reading space').replace('round504-','round511-')
s=s.replace('<details>',Path('stage.html').read_text(encoding='utf8')+'<details>',1)
s=s.replace("function load(){releaseLinks();","function loadLive(){releaseLinks();").replace("$('reset').onclick=load;","")
s=s.replace("function vote(){","""function vote(){
 $('nextDesign').disabled=!ballots.some((v,i)=>i!==index&&!v.design);
 $('nextDesign').textContent=$('nextDesign').disabled?'No other unrated designs':'Next design';""")
opts='<optgroup label="Draft layout">'+''.join(f'<option value="view.{w}">{title}</option>' for title,w in [('Draft',1),('Short',2),('Wide',3),('Return',4)])+'</optgroup>'
s=s[:s.index('<optgroup')]+opts+s[s.index('</select>',s.index('<optgroup')):]
assert s.count('\nload()\n')==1
s=s.replace('\nload()\n','\n'+Path('stage.js').read_text(encoding='utf8')+'\n').replace('Replay tests','Draft views').replace('Replay shows native tabs. 1 and 2 are the original tabs. 3 is a fresh visit.','')
s=s.replace("ballots.filter(x=>x.design&&x.behavior).length+' complete pairs out of '+records.length", "ballots.filter(x=>x.design).length+' of '+records.length+' designs rated · '+ballots.filter(x=>x.behavior).length+' interactions rated'")
s=s.replace("No other unrated designs","Last design")
s=s.replace('Skill on ','Layout change on ').replace('Reading space','Short-screen layouts')
assert 'function loadLive()' in s and 'id="first"' in s
Path('Review.html').write_text(s.replace('__ROWS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
Path('frames.json').write_text(json.dumps(proof))
print(len(records),len(proof),Path('Review.html').stat().st_size)

