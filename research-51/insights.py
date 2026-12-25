"""Readable matched secondary observations. Never mix with primary scores."""
from review import *
from supplement import collect
import csv,html
def rows(n):return list(csv.DictReader((root/n).open(encoding='utf8')))
def show():
 collect()
 paired={}
 for d in rows('additional.csv'):
  key,arm=d['revision'].rsplit('-',1)
  if key not in read(root/'metrics.json'):continue
  paired.setdefault((d['task'],d['condition'],key),{})[arm]=d['result']
 agg={}
 for (task,condition,trial),values in paired.items():
  a=agg.setdefault((task,condition),[0,0,0,0])
  if not all(values.get(k) in ['pass','fail'] for k in ('skill','control')):
   a[3]+=1
   continue
  for i,k in enumerate(('control','skill')):a[i]+=values[k]=='pass'
  a[2]+=1
 summary=[]
 for (task,condition),(c,s,n,x) in sorted(agg.items()):
  summary.append([task,condition,f'{c}/{n}' if n else '—',f'{s}/{n}' if n else '—',x])
 sizes={}
 for r in rows('reach.csv'):
  if r['trial'].endswith('draft'):continue
  name,arm=r['trial'].rsplit('-',1)
  app=name.split('-')[0]
  if name not in read(root/'metrics.json') or int(r['height'])!={'relay':480,'burr':650,'folio':650}[app]:continue
  sizes.setdefault(name,{})[arm]=r
 space=[]
 for name,v in sorted(sizes.items()):
  if not all(k in v for k in ('control','skill')):continue
  c,s=v['control'],v['skill']
  if not c['main_h'] or not s['main_h']:continue
  space.append([name,c['height'],c['main_h'],s['main_h'],f"{int(s['main_h'])-int(c['main_h']):+d}"])
 def table(t,items):
  return '<div><table><thead><tr>'+''.join('<th>'+h+'</th>' for h in t.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(x))+'</td>' for x in row)+'</tr>' for row in items)+'</tbody></table></div>'
 s="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Additional observations · UX Instinct</title><style>
 *{box-sizing:border-box}body{margin:0 auto;padding:36px 5vw 72px;max-width:1100px;background:#f6f5ee;color:#163b36;font:16px/1.55 system-ui}h1,h2{font:normal clamp(32px,5vw,55px)/1.08 Georgia;letter-spacing:-.03em}h2{font-size:30px;margin:40px 0 8px}p{max-width:720px}a{color:inherit;text-underline-offset:4px}div{max-width:100%;overflow:auto}table{border-collapse:collapse;width:100%;font-size:14px;font-variant-numeric:tabular-nums}th,td{padding:12px 8px;border-bottom:1px solid #b6c6bb;white-space:nowrap;text-align:right}th{background:#e6ebe3}td:first-child,th:first-child{text-align:left}tr:hover{background:white}footer{display:flex;gap:18px;flex-wrap:wrap;margin-top:30px}</style>
 <a href="Results.html">← Primary results</a><h1>Where the apps differ</h1><p>These exploratory checks are outside the primary scores. Counts apply to the named condition. The same applications appear in multiple rows. An excluded pair has an unresolved result, incomplete evidence or no overlapping writes in a timing check.</p>
 <h2>Interrupted work and navigation</h2>"""
 s+=table('Task|Condition|General|Guided|Excluded',summary)
 s+='<p>The grinder check taps the lid and knob at display scales of 1.5 and 2. Two tabs queue a message and save a draft in different rooms. Quote navigation targets the second identical message and checks focus and return position. The delay test schedules Web Lock requests 350 ms later and leaves synchronous writes alone.</p><h2>Visible workspace on a narrow screen</h2><p>At 390 CSS pixels wide, measure the visible height of the translation field, message list or 3D canvas. The shorter messenger viewport approximates limited space with the text field focused. All numbers are CSS pixels. Scrolling may reveal additional content. More space alone does not establish preference.</p>'
 s+=table('Trial|Viewport height|General|Guided|Change',space)
 s+='<footer><a href="additional.csv">Extra checks</a><a href="reach.csv">Viewport data</a><a href="Messages.html">Try messages</a><a href="Conflict.html">Try translations</a></footer></html>'
 tmp=root/'Insights.tmp'
 tmp.write_text(s,encoding='utf8')
 tmp.replace(root/'Insights.html')
 print(len(summary),len(space))
if __name__=='__main__':show()

