import json,csv,html,statistics,collections
from pathlib import Path
root=Path(__file__).resolve().parent
get=lambda p:p.read_text(encoding='utf8')
read=lambda p:json.loads(get(p))
def load(f):return list(csv.DictReader((root/f).open(encoding='utf8')))
rows=load('outcomes.csv')
changes=load('change.csv')
pairs=sorted(set(x['pair'] for x in rows))
summary=[]
def score(group,arm):return f"{sum(x[arm]=='pass' for x in group)}/{len(group)}"
def group(name,sub):
 summary.append([name,score(sub,'control'),score(sub,'skill'),sum(x['control']=='?' or x['skill']=='?' for x in sub)])
group('All checks',rows)
for k,name in [('press','Quire'),('sound','Soundings'),('stage','Blocking'),('sol','Sol'),('astra','Astra')]:
 group(name,[x for x in rows if k in x['pair']])
broken={d.name for d in (root/'corrections').iterdir() if (d/'start.json').is_file()}
clean=[x for x in rows if not any(x['pair']+'-'+arm in broken for arm in ['control','skill'])]
group('Pairs where both started',clean)
group('Both started, excluding isolated cancel', [x for x in clean if x['task']!='cancel'])
def closer(sub):
 return [sum(float(x['skill_pct'])<float(x['control_pct']) for x in sub),sum(float(x['skill_pct'])==float(x['control_pct']) for x in sub),len(sub)]
def table(head,body):
 return '<div class=flow><table><thead><tr>'+''.join('<th>'+html.escape(x)+'</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(x))+'</td>' for x in row)+'</tr>' for row in body)+'</tbody></table></div>'
def change(x):return float(x['skill_pct'])-float(x['control_pct'])
def diff(x):return round(float(x),2)
s="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Round 58 · Outcomes</title><style>*{box-sizing:border-box}body{margin:48px auto;background:#f6f4ef;color:#163c33;font:16px/1.55 system-ui;max-width:960px;padding:0 18px}h1,h2{font:normal 42px Georgia}h2{font-size:30px}a{color:inherit}table{width:100%;border-collapse:collapse;background:white}td,th{padding:10px 13px;text-align:left;border-bottom:1px solid #dadad3}th{font-size:14px}td:first-child{font-weight:600}.flow{overflow:auto}summary{margin:18px 0;cursor:pointer;font-weight:650}p{max-width:780px}</style>
<a href="Start.html">← Review desk</a><h1>What changed in the apps?</h1>"""
s+=f'<p>{len(pairs)} pairs from three shared drafts. Each task must pass at 390 and 1280 pixels. Repeated checks within one app are correlated. A startup failure counts against every task on that output. The last rows show the effect of excluding broken pairs and a synthetic pointer event. No user preferences enter these numbers.</p>'
s+=table(['Subset','General revision','With checks','Unresolved rows'],summary)
s+='<h2>How to interpret the differences</h2><p>Quire checks independent chapters and competing changes in two tabs. Search checks include opening a channel, a visible return button and keyboard focus. Returning to results and refocusing a row are related. The stage checks include ending drags after a window blur, lost pointer capture, ordinary release or an isolated cancellation event. Browser-emulated touch also releases capture. Report that separate result before drawing conclusions about phones.</p>'
s+='<p>Two Quire revisions failed to start. <a href="Repaired.html">Try the separate repair replay</a>. Each received one model correction using only the original app and the browser error. Those changes are excluded from the table above.</p>'
s+='<h2>Resting screen</h2>'
c,t,n=closer(changes)
s+=f'<p>The guided revision changed fewer pixels in {c} of {n} matching screenshots, with {t} ties. A pixel counts if any RGB channel changed by more than 16 on a scale of 255. A useful layout fix can move many pixels. Judge design in the blind review.</p>'
s+='<details><summary>See changed area by viewport</summary>'+table(['App and run','Width','General %','Guided %'],[[x['pair'],x['width'],diff(x['control_pct']),diff(x['skill_pct'])] for x in changes])+'</details>'
s+='<h2>Inspect each comparison</h2>'
words={'blur':'Window blur','lost':'Lost capture','release':'Normal release','cancel':'Isolated pointer cancellation'}
for p in pairs:
 matches=[r for r in rows if r['pair']==p]
 s+='<details><summary>'+p+' · '+score(matches,'control')+' general · '+score(matches,'skill')+' guided</summary>'+table(['Task','General 390','Guided 390','General 1280','Guided 1280'],[[words.get(x['task'],x['task']),*[x[k] for k in ['control390','skill390','control1280','skill1280']]] for x in matches])+'</details>'
s+='<p>See <a href="protocol.md">the original plan</a> and <a href="README.md">the methods and limitations</a>.</p></html>'
(root/'Results.html').write_text(s,encoding='utf8')
print(summary,closer(changes))
print('ordinary pairs only',closer([x for x in changes if x['pair'] in {y['pair'] for y in clean}]))
for a in ['control','skill']:
 usage=[read(f)['usage'][0] for f in (root/'pilot').glob('*-'+a+'.json')]
 print(a,len(usage),{k:round(statistics.mean(v[k] for v in usage)) for k in ('input_tokens','cached_input_tokens','output_tokens')})
