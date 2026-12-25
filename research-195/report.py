from transfer import *
from samples import samples
import statistics
revision=root.name=='research-195'
arms=['control','prior','nudge'] if revision else ['control','nudge']
pages=['Review','Revision'] if revision else ['Review']
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
rows=[]
for k in tasks:
 for m in models:
  for arm in arms:
   name=k+'-'+m.split('-')[-1]+'-'+arm
   f=out/(name+'.html')
   meta=matches(f)
   expected='' if arm=='control' else get((root.parent/'research-193' if arm=='prior' else root)/'revised.txt').strip()
   assert meta['model']==m and meta['hint']==expected and meta['arm']==('nudge' if arm=='prior' else arm)
   samples(f)
   row=dict(build=name,model=m,arm=arm)
   for mode in modes:
    runs=[read(here/(name+'.'+rep+'.'+mode)) for rep in ['one','two']]
    assert all(len(set(r['baseline']))==(1 if mode.startswith('chat') else 2) for r in runs),name
    for key in ['history','focus','first','second','return','private','pass']:
     row[mode+' '+key]=int(all(r[key] for r in runs))
    row[mode+' consistent']=int(runs[0]['steps']==runs[1]['steps'])
    row[mode+' wrong']=int(any(first in step[1] for r in runs for step in r['steps'] if step[0]=='Second'))
   bound=read(here/(name+'.boundary'))
   assert bound['source']==meta['output'] and not bound.get('issue') and not bound['errors'],name
   row['boundary']=int(bound['pass'])
   row['wrong']=int(bound['wrong'])
   h=read(f.with_suffix('.handoff'))
   for key in ['typing','survived','once','private','pass']:row['offline '+key]=int(h[key])
   row['departure']=int(read(here/(name+'.departure'))['pass'])
   sw=read(f.with_suffix('.sweep'))
   assert sw['source']==meta['output'] and len(sw['rows'])==57 and not sw['errors']
   row['fits']=int(all(d<=1 for _,d in sw['rows']))
   row['text']=int(not any(d['hits'] for d in read(f.with_suffix('.layout')).values()))
   row['hint']=len(meta['hint'])
   row['outputTokens']=meta['usage'][0]['output_tokens']
   row['loaded']=int(any(t['route'] and t['status']=='completed' for t in meta['traces']))
   rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
table=['| Scenario | Without | 2.17.39 |'+(' 2.17.40 |' if revision else ''),'|---|'+'---:|'*len(arms)]
def metric(title,keys):
 table.append('| '+title+' | '+' | '.join(str(sum(all(r[k] for k in keys) for r in rows if r['arm']==a))+'/4' for a in arms)+' |')
for mode,title in zip(modes,['Chat shortcuts','Translation shortcuts','Chat browser commands','Translation browser commands']):
 metric(title,[mode+' pass'])
metric('All four routes twice',[m+' pass' for m in modes])
for label,prefix in [('Drafts','chat'),('Translations','prose')]:
 metric(label+' correct on reopen via both methods',[prefix+m+' '+key for m in ['keys','browser'] for key in ['first','second']])
metric('Wrong chapter marker via browser Redo (lower is better)',['chatbrowser wrong'])
metric('Sequential keys through empty draft and reopen',['boundary'])
metric('Wrong chapter marker via sequential keys (lower is better)',['wrong'])
metric('Immediate typing after Send',['offline typing'])
metric('New draft survives reconnect',['offline survived'])
metric('First marker appears once after reconnect',['offline once'])
metric('Offline edit, switch, restart, reconnect and recheck',['departure'])
metric('Entire offline cycle',['offline pass'])
metric('No excess document width across 57 sizes',['fits'])
metric('No DOM text warnings at four widths',['text'])
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(read(here/'sequence.json'))==1200*len(pages)
for page in pages:
 panels=read(here/('check'+page+'.json'))
 assert len(panels)==16 and all(not p.get('issue') for p in panels)
links=' · '.join('['+page+'](http://127.0.0.1:48731/'+root.name.split('-')[1]+'/'+page+')' for page in pages)
Path('README.md').write_text('# Palabra · Chapter switching\n\n'+links+'\n\n'+get(here/'protocol.md')+'\n\n'+'\n'.join(table)+'\n\n'+get(here/'notes.md'),encoding='utf8')
dest='Palabra-'+root.name.split('-')[1]+'.zip'
with zipfile.ZipFile(dest,'w',8) as z:
 for p in [*here.iterdir(),*out.glob('show*'),archive,root/'fix/route.py',root/'fix/library.json']:
  if p.is_file() and (p==archive or p.suffix not in ['.zip','.initial','.log','.attempt']) and 'vote' not in p.name.lower():z.write(p,p.name if p==archive else p.relative_to(root))
assert not zipfile.ZipFile(dest).testzip()
