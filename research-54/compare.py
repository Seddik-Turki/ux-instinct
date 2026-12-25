"""Compare the held fixed general revisions and both frozen skill versions."""
from report import *
import html
import conflict_review
def combine(r,arm):return status([r[arm+str(w)] for w in [390,1280]])
def export():
 report()
 conflict_review.build()
 past=root/'prior'
 prior=list(csv.DictReader((past/'outcomes.csv').open()))
 rows=list(csv.DictReader((root/'outcomes.csv').open()))
 table=[]
 for row in rows:
  prev=next(d for d in prior if d['pair']==row['pair'] and d['task']==row['task'])
  assert all(prev['control'+str(w)]==row['control'+str(w)] for w in [390,1280])
  table.append([row['pair'],row['task'],combine(row,'control'),combine(prev,'skill'),combine(row,'skill')])
 with (root/'versions.csv').open('w',newline='') as fh:
  wr=csv.writer(fh)
  wr.writerow(['pair','task','general','2.13.8','2.13.9'])
  wr.writerows(table)
 current=read(root/'metrics.json')
 old=read(past/'metrics.json')
 for key,data in current.items():
  for arm in ('draft','control'):
   f=data['files'][arm]
   assert pilot.sha((out/(f+'.html')).read_bytes())==read(past/'outputs.json')[f]
  assert all(data['drift'][str(w)]['control']==old[key]['drift'][str(w)]['control'] for w in (390,1280))
 shared=[r for r in table if '?' not in r[2:]]
 def cells(items):return '<tr>'+''.join('<td>'+html.escape(str(s))+'</td>' for s in items)+'</tr>'
 taskrows=''
 for task in dict.fromkeys(r[1] for r in table):
  part=[r for r in shared if r[1]==task]
  taskrows+=cells([task]+[str(sum(r[i]=='pass' for r in part))+' / '+str(len(part)) for i in [2,3,4]])
 totals=[str(sum(r[i]=='pass' for r in shared))+' / '+str(len(shared)) for i in [2,3,4]]
 taskrows+=cells(['Total',*totals])
 page=(root/'Results.html').read_text(encoding='utf8')
 section='<h2>Same starting editor</h2><p>The first two columns reuse round 51. New runs share that draft. The brief was already known when the guidance changed. Read these as diagnostics. Unclear tasks are excluded across all three versions.</p><table><thead><tr><th>Folio</th><th>General</th><th>2.13.8</th><th>2.13.9</th></tr></thead><tbody>'+taskrows+'</tbody></table><p><a href="versions.csv">Download trial results</a> · <a href="Conflict.html">Try saved copies</a></p>'
 page=page.replace('<h2>In',section+'<h2>In',1)
 if section not in page:page=page.replace('<footer>',section+'<footer>')
 (root/'Results.html').write_text(page,encoding='utf8')
 print('Matched',totals,flush=True)
if __name__=='__main__':export()
