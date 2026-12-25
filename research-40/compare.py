"""Contrast all revisions from matched drafts. Retain failures in denominators."""
from pathlib import Path
import csv,json
root=Path(__file__).resolve().parent
def data(n):
 with (root/n).open(encoding='utf8') as f:return list(csv.DictReader(f))
def match():
 current=data('overall.csv')
 previous={(r['pair'],r['task']):r for r in data('previous.csv')}
 rows=[]
 for r in current:
  old=previous[r['pair'],r['task']]
  for w in ('390','1280'):
   for a in ('control','draft'):assert old[a+w]==r[a+w]
  def status(r,a):
   vals=[r[a+w] for w in ('390','1280')]
   return 'fail' if 'fail' in vals else '?' if '?' in vals else 'pass'
  rows.append([r['pair'],r['task'],status(r,'control'),status(old,'skill'),status(r,'skill')])
 pairs={r[0] for r in rows}
 for r in data('supplemental.csv'):
  if r['pair'] in pairs and r['check']=='Enter inserts newline · 390':
   old=next(x for x in data('previous-extra.csv') if x['pair']==r['pair'] and x['check']==r['check'])
   rows.append([r['pair'],'Supplemental · Enter at 390',r['control'],old['skill'],r['skill']])
 with (root/'versions.csv').open('w',newline='',encoding='utf8') as f:
  wr=csv.writer(f)
  wr.writerow(['trial','task','general','2.12.2','2.13.0'])
  wr.writerows(rows)
 html='<h2>Same drafts across versions</h2><p>The general revision is shared. Each guided revision is an independent generation. This replay targeted known failures. It is too small to rank models or predict general performance.</p><table><thead><tr><th>Task group</th><th>General</th><th>2.12.2</th><th>2.13.0</th></tr></thead><tbody>'
 for name in ['Beacon','Margin','Primary total','Enter at 390']:
  selected=[r for r in rows if (r[1].startswith('Supplemental') if name=='Enter at 390' else not r[1].startswith('Supplemental') and (name=='Primary total' or r[0].startswith(name.lower())))]
  valid=[r for r in selected if '?' not in r]
  html+='<tr><td>'+name+'</td>'+''.join(f'<td>{sum(r[i]=="pass" for r in valid)} / {len(valid)}</td>' for i in (2,3,4))+'</tr>'
 return html+'</tbody></table><p>Enter at 390 is supplemental. <a href="versions.csv">View individual results</a>.</p>'
if __name__=='__main__':print(match())

