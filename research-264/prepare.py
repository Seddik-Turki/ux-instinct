from pathlib import Path
src=Path('../research-257')
def get(f):return (src/f).read_text(encoding='utf8')
def put(f,s):Path(f).write_text(s,encoding='utf8')
for f in ['test.py','exercise.py','labels.py','shift.py','report.py','shift_report.py','audit.py']:
 s=get(f).replace("['arch','staircase','bench']","['sofa','armchair','table']").replace('arch|staircase|bench','sofa|armchair|table').replace("'staircase'","'armchair'")
 s='\n'.join(l for l in s.splitlines() if 'Verified shader link failure' not in l)+'\n'
 if f=='exercise.py':
  s=s.replace("'canvas','list'","'canvas','list','tab'").replace("  else:pick(p,name,'armchair')","""  elif mode=='list':pick(p,name,'armchair')
  else:
   r['reached']=False
   for _ in range(32):
    p.keyboard.press('Tab')
    current=p.evaluate('''()=>{let e=document.activeElement;return [e.tagName,e.id,e.className,(e.innerText||'').trim().slice(0,90),e.getAttribute('aria-label')||'']}''')
    if current[0] in ['BUTTON','DIV','A','TR','LI','ARTICLE','SPAN','SECTION'] and re.search(settings(name).get('tabRx',r'armchair|arm chair|lounge chair|blue chair'),' '.join(str(z) for z in current[3:]),re.I) and not re.search(r'hide|rotate|delete|remove|show only',' '.join(str(z) for z in current[3:]),re.I):
     r['reached']=True
     break
   r['target']=current""")
  s=s.replace("r['picked']=r['selected']","r['picked']=r.get('reached',True) and r['selected']")
 if f=='audit.py':
  s=s[:s.index(" if f.stem==")]+s[s.index(" if not f.with_suffix('.twice')"):]
  s=s.replace('len(records)==7','len(records)==8').replace("'list','name'","'list','tab','name'")
 if f=='report.py':
  s=s[:s.index('if len(rows)==7:')]+"if len(rows)==8:\n"+s[s.index(" with open('results.csv'"):]
  s=s.replace(" rows.append(row)"," tab=read(f.with_suffix('.tab'))\n assert not tab.get('issue') and not tab['errors']\n row.update(reached=int(tab['reached']),tabMove=int(tab['picked']),tab=int(tab['pass']))\n rows.append(row)")
 if f=='shift_report.py':
  s=s[:s.index('if len(rows)==14:')]+"if len(rows)==16:\n"+s[s.index(" with open('shifts.csv'"):]
 put(f,s)
if not Path('adapters.json').exists():put('adapters.json','{}')
