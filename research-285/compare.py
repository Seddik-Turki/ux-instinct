from summary import *
import base64,re
src=lab.parent/'research-280'
sys.path.insert(0,str(src))
from preview import preview,render
from responsive import responsive
text=lambda f:f.read_text(encoding='utf8')
for page in ['Review','Revision']:
 rows=[]
 for i in [1,2]:
  for model in ['astra','sol']:
   key=f'show{i}-{model}'
   apps=[];samples=[];tests=[]
   for n in [278,280]:
    name=key+('-nudge' if n==280 or page=='Revision' else '-control')
    f=lab.parent/f'research-{n}/outputs'/(name+'.html')
    d=get(f.with_suffix('.json'))
    assert d['model'].endswith(model)
    apps.append(preview(f) if n==280 else render(text(f)))
    samples.append({str(w):base64.b64encode(f.with_suffix(f'.{w}.jpg').read_bytes()).decode() for w in [320,390,600,768,1280]})
    r=get(lab.parent/f'research-281/focus-{n}'/(name+'.json'))
    assert r['source']==d['output'] and not r.get('issue') and r['setup']
    tests.append(dict(recovery=[[x['briefing'],x['copies'],x['draft']] for x in extract(n,name)],typing=[r['typedOK'],r['selection'],r['restored']]))
   rows.append(dict(id='turn285-'+key,label='Tideline · '+('Revisions' if page=='Revision' else 'Recovery')+' · '+str(len(rows)+1),apps=apps,samples=samples,tests=tests,model=d['model'],task='Edit the briefing, send a message and start another without clicking the field. Compare how the designs handle these tasks.'))
 s=text(lab.parent/'research-58/review.template.html')
 s=s.replace('58-v1','285-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 285 · Tideline').replace('round58.csv','round285'+page+'.csv')
 if page=='Revision':s=s.replace('Skill on ','Later revision on ')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Compare '+('two revisions of the skill' if page=='Revision' else 'the skill with an unassisted build')+'. Rate design first. These are the same builds used for the earlier Tideline studies.</small>',s)
 s=s.replace('</details>',text(lab/'matrix.html')+'</details>',1).replace('function load(){',text(lab/'matrix.js')+'\nfunction load(){renderMatrix();',1)
 s=responsive(s)
 s=s.replace('<button id="both">','<button id="compareSize">Compare sizes</button><button id="both">',1).replace('<div id="panels">',text(src/'visual.html')+'<div id="panels">',1)
 s=s.replace('function load(){',text(lab.parent/'research-284/toolbar.js')+'\n'+text(src/'visual.js')+'\nfunction load(){',1)
 (lab/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
