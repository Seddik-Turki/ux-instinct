from pathlib import Path
p=Path('motion.py')
s=p.read_text().replace("from probe import *","from probe import *\nfrom contextlib import ExitStack").replace("with application(b,f,1280) as (tab,errors):","with ExitStack() as stack:\n  tab,errors=stack.enter_context(application(b,f,1280))")
s=s.replace("'reload','commit'","'reload','fresh','commit'").replace("    gesture(p,r['grip']);p.mouse.up();snap('commit')","""    p.close()
    tab,extra=stack.enter_context(application(b,f,1280))
    p=tab();p.wait_for_timeout(900)
    for key,txt in zip(fields,['Brass plate. ','Two bolts. ','Try the blue finish.']):insert(p,n,key,txt)
    p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(350);snap('fresh')
    gesture(p,r['grip']);p.mouse.up();snap('commit')""").replace("  r['errors']=errors","  r['errors']=errors+(extra if 'extra' in locals() else [])")
p.write_text(s)
p=Path('score.py');s=p.read_text().replace("a['reload'][idx]","a['fresh'][idx]").replace("a['undo'],a['reload']","a['undo'],a['fresh']");p.write_text(s)
p=Path('gallery_build.py');p.write_text(p.read_text().replace("'Reload','Commit drag'","'Reload','Fresh context','Commit drag'"))
p=Path('methods.md');p.write_text(p.read_text().replace('Repeat the same drag after reload','After checking reload, use a fresh context with the same edits so a failed cancel cannot move the target. Repeat the same drag'))
folder=Path('pilot');folder.mkdir()
for part in ['lower','upper']:
 for f in Path('checks').glob('show2-sol-control.'+part+'.*'):
  assert not (folder/f.name).exists()
  f.rename(folder/f.name)

