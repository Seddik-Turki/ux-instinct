from pathlib import Path
def patch(src,dst,*pairs):
 s=Path(src).read_text(encoding='utf8')
 for a,b in pairs:s=s.replace(a,b)
 Path(dst).write_text(s,encoding='utf8')
patch('common.py','later.py',('from study import','from followup import'),('freeze.json','followup-freeze.json'))
patch('scout.py','fresh.py',('from common import','from later import'))
patch('tasks.py','later_tasks.py',('from common import','from later import'))
patch('compare.py','compare.py',("if arm=='recovery'","if arm in ('recovery','durable')"))
patch('overlap.py','extra.py',('recovery','durable'),("['astra','sol']","['sol','astra']"))
patch('access.py','new_access.py',("'recovery'","'durable'"),("if 'astra' in f.stem:","if p.locator(selectors[f.stem]['conflict']).evaluate('e=>e.tagName')=='SELECT':"),("p.locator('#variants')","p.locator(selectors[f.stem]['conflict'])"),("p.locator('#conflict')","p.locator(selectors[f.stem]['conflict'])"))
