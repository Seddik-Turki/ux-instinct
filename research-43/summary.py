from pathlib import Path
import csv,json,collections,statistics
p=Path(__file__).resolve().parent
data=json.loads((p/'metrics.json').read_text())
rows=list(csv.DictReader((p/'outcomes.csv').open()))
def report(rows):
 for group in ('all','wing','liner','kinetic','astra','sol'):
  matches=[r for r in rows if group=='all' or group in r['pair']]
  if not matches:continue
  def combined(r,a):
   v=[r[a+str(w)] for w in (390,1280) if r[a+str(w)]!='n/a']
   return 'fail' if 'fail' in v else '?' if '?' in v else 'pass'
  tab=collections.Counter((combined(r,'control'),combined(r,'skill')) for r in matches)
  print(group,len(matches),tab)
report(rows)
pairs=[x for item in data.values() for x in item['drift'].values()]
print('closer',sum(r['control']>r['skill'] for r in pairs),len(pairs))
for a in ('control','skill'):print(a,'median',statistics.median(x[a] for x in pairs))
for arm in ('control','skill'):
 usage=[json.loads(f.read_text())['usage'][-1] for f in (p/'pilot').glob('*-'+arm+'.json')]
 print(arm,len(usage),{k:round(statistics.mean(x[k] for x in usage)) for k in ('input_tokens','cached_input_tokens','output_tokens')})
