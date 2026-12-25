from outcomes import *
def load(f):
 return read(root/f) if (root/f).exists() else {}
def score(v):
 return 'pass' if v is True else 'fail' if v is False else '?'
def probe(s):
 app=s.split('-')[0]
 layout=load(s+'-layout.json') or load(app+'-results.json')
 for w in ('390','1280'):
  size=layout.get(s+w,{})
  yield 'No horizontal overflow · '+w,score(size.get('overflow')==False if size and not size.get('errors') else None)
 if app=='beacon':
  keys=load(s+'-keys.json')
  for w in ('390','1280'):
   for k in ['Enter','Shift+Enter','Control+Enter','Meta+Enter','composition']:
    row=keys.get(w,{})
    d=row.get(k,{})
    good=None
    if d and not row.get('errors'):
     if k in ('Control+Enter','Meta+Enter'):good=d['sent']==1 and not d['retained']
     else:good=d['sent']==0 and d['retained'] and (k=='composition' or d['linebreak'])
    yield {'Enter':'Enter inserts newline','Shift+Enter':'Shift+Enter inserts newline','Control+Enter':'Ctrl+Enter sends','Meta+Enter':'Meta+Enter sends','composition':'IME event keeps text'}[k]+' · '+w,score(good)
   yield 'Same-tab draft reload · '+w,outcome(root/(s+'-actions.json'),w,'delivery.same_tab_reload')
  cold=load(s+'-cold.json')
  yield 'Two intentional identical sends',score(cold.get('success') if not cold.get('errors') else None)
 elif app=='prism':
  for w in ('390','1280'):
   for label,k in [('Part retains focus','focus'),('Modified F stays windowed','modifier')]:
    yield label+' · '+w,outcome(root/(s+'-actions.json'),w,'controls.'+k)
  r=load(s+'-retina.json')
  for w in ('390','920'):
   d=r.get(w,{})
   yield '2× buffer width · '+w,score(abs(d['client']*2-d['backing'])<=1 if d and not r.get('errors') else None)
def render(records):
 rows=[]
 totals=collections.defaultdict(list)
 for base,d in records.items():
  tests=[dict(probe(d['files'][a])) for a in ('draft','control','skill')]
  for label in tests[0]:
   values=[t[label] for t in tests]
   app=base.split('-')[0].title()
   rows.append([base,label,*values])
   if '?' not in values[1:]:totals[app,label].append(values[1:])
 with (root/'supplemental.csv').open('w',newline='',encoding='utf8') as f:
  writer=csv.writer(f)
  writer.writerow(['pair','check','draft','control','skill'])
  writer.writerows(rows)
 html='<details><summary>Additional checks outside the primary score</summary><p>Each row counts matched pairs with clear results. Widths are CSS pixels. Beacon starts with Enter for a newline and Ctrl or Meta plus Enter to send. The composition check simulates a keyboard event. It cannot reproduce an entire input method.</p>'
 for app in sorted({r[0] for r in totals}):
  html+=f'<h3>{app}</h3><table><thead><tr><th>Check</th><th>Control</th><th>Skill</th></tr></thead><tbody>'
  for (name,k),v in totals.items():
   if name!=app:continue
   html+=f'<tr><td>{k}</td>'+''.join(f'<td>{sum(x[i]=="pass" for x in v)} / {len(v)}</td>' for i in range(2))+'</tr>'
  html+='</tbody></table>'
 return html+'</details>'
