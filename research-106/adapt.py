from pathlib import Path
def edit(f,a,b):
 p=Path(f)
 s=p.read_text(encoding='utf8')
 assert a in s
 p.write_text(s.replace(a,b),encoding='utf8')
Path('restore.py').write_bytes(Path('../research-105/restore.py').read_bytes())
edit('restore.py',"work.parent/'research-105'","work")
edit('restore.py'," if name=='cue-astra-control':",""" if name=='cue-astra-recoverable':
  click('#history')
  for i in range(p.locator('#list option').count()):
   p.select_option('#list',index=i)
   if p.locator('#preview').text_content()==original:break
  else:raise AssertionError('No original preview')
  click('#restore')
 elif name=='cue-astra-control':""")
edit('history.py',' raise ValueError(name)',""" if name=='cue-astra-recoverable':
  click('#history')
  texts=[]
  for i in range(p.locator('#list option').count()):
   p.select_option('#list',index=i)
   texts.append(p.locator('#preview').text_content())
  return texts
 raise ValueError(name)""")
edit('restore.py'," r['restored']=snap(p)"," r['restored']=snap(p)\n r['editedFull']=edited\n r['restoredFull']=restored")
edit('history.py',"     r['previews']=", """     if 'editedFull' in state:
      r['exactPrevious']=state['editedFull'] in texts
      r['exactRestored']=state['restoredFull'] in texts
     r['previews']=""")
