from pathlib import Path
import shutil,json
old=Path('../research-408')
for name in 'adapter.py allFull.py allowed.json ballot_test.py child-storage.js common.py compare.py compose.py delivery.py failures.json frames.py gallery_build.py inventory.py live_tab.py peer.js preview.py probe.py reconnect.py responsive.py score.py special.py steps.py summary.py supplement.py survey.py toolbar.js visual.js'.split():
 p=Path(name)
 assert not p.exists()
 s=(old/name).read_text(encoding='utf8')
 if name in ['compare.py','live_tab.py','steps.py','ballot_test.py','gallery_build.py']:s=s.replace('408','410').replace('Folio · Editorial desk','Folio · Edition recovery')
 if name=='probe.py':s=s.replace("t=show(p,n,'label');t.click()", "t=show(p,n,'essay' if m=='essay' else 'label');t.click()")
 if name=='gallery_build.py':s=s.replace("def pair(f):","allm['essay']=modes['undo']\nsections.append(('Undo from essay',['Before restore','Restored edition','Undo in essay','Redo']))\ndef pair(f):")
 if name=='summary.py':s=s.replace('for key,model,arm in plan:',"for key,model,_ in plan:\n for arm in ['control','nudge']:").replace('==42','==46')
 if name=='summary.py':s=s[:s.index(' n=key')]+''.join(' '+line for line in s[s.index(' n=key'):s.index("for arm in ['control','nudge']:",s.index(' n=key'))].splitlines(True))+s[s.index("for arm in ['control','nudge']:",s.index(' n=key')):]
 p.write_text(s,encoding='utf8')
for d in ['survey','checks','outputs']:
 Path(d).mkdir(exist_ok=True)
 for p in (old/d).glob('*-control.*'):
  if p.suffix in ['.html','.json','.jpg'] and 'issue' not in p.name:shutil.copyfile(p,Path(d)/p.name)
c=json.loads((old/'selectors.json').read_text(encoding='utf8'))
Path('selectors.json').write_text(json.dumps({k:v for k,v in c.items() if k.endswith('control')},indent=2))
