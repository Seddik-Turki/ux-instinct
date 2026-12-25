from pathlib import Path
import re
for f in ['results.py','replay.html','replay.js','compare.py','verify.py']:
 s=Path('../research-280',f).read_text(encoding='utf8')
 s=s.replace('Tideline','Marigold').replace('walk','film').replace('Briefing','Announcement').replace('briefing','announcement').replace('visitor announcement','stage announcement').replace('Change departure','Change film')
 if f=='results.py':
  s=s[:s.index(" if k in ['repeat','focus']:")]+" r=read(f.with_suffix('.'+k))\n"+s[s.index(" assert r['source']"):]
  s=s.replace('for k in scenes:',"for k in ['offline','peer']:")
 if f=='compare.py':
  s=s.replace('apps=[];samples=[];runs=[]','apps=[];samples=[];runs=[];tests=[]')
  s=s.replace('   apps.append(preview(f))',"""   test={}
   for k in ['note','chat']:
    d=read(root/'conflicts'/(name+'.'+k+'.json'))
    assert d['source']==meta['output'] and not d.get('issue') and not d['errors']
    assert all(len(v)==2 and all(isinstance(x,str) for x in v) for v in d['pairs'])
    test[k]=d['pairs']
   tests.append(test)
   apps.append(preview(f))""").replace('model=m,apps=apps','model=m,tests=tests,apps=apps')
  s=s.replace('<button id="compareSize">','<button id="openLab">Try conflicting drafts</button><button id="compareSize">').replace("get(root/'visual.html')","get(root/'lab.html')+get(root/'visual.html')").replace("get(root/'visual.js')","get(root/'toolbar.js')+'\\n'+get(root/'lab.js')+'\\n'+get(root/'visual.js')")
 Path(f).write_text(s,encoding='utf8')
for f,k in [('focus.py','focus'),('run.py','repeat')]:
 s=Path('../research-281',f).read_text(encoding='utf8')
 s='from workflow import *\nn=291\n'+s[s.index('def test('):]
 s=s.replace("if n==280 and 'control' in name:continue","if len(sys.argv)>1 and sys.argv[1] not in name:continue").replace("dest=where/(name+'.json')","dest=f.with_suffix('."+k+"')")
 Path(k+'.py').write_text(s,encoding='utf8')
