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
   expected='' if arm=='control' else get((root.parent/'research-200' if arm=='prior' else root)/'revised.txt').strip()
   assert meta['model']==m and meta['hint']==expected and meta['arm']==('nudge' if arm=='prior' else arm)
   samples(f)
   row=dict(build=name,model=m,arm=arm)
   row['started']=1
   for key in ['plain','same','changed','pending']:
    test=read(here/(name+'.'+key))
    for measure in ['pass','history','kept','draft','saved','private']:row[key+' '+measure]=int(test[measure])
   for mode in modes:
    runs=[read(here/(name+'.'+rep+'.'+mode)) for rep in ['one','two']]
    assert all(len(set(r['baseline']))==(1 if mode.startswith('chat') else 2) for r in runs),name
    for key in ['history','focus','first','second','return','private','pass']:
     row[mode+' '+key]=int(all(r[key] for r in runs))
    row[mode+' consistent']=int(runs[0]['steps']==runs[1]['steps'])
    row[mode+' wrong']=int(any(first in step[1] for r in runs for step in r['steps'] if step[0]=='Second'))
    visit=read(here/'revisit'/(name+'.'+mode))
    for key in ['pass','both','wrong','focus']:row[mode+' visit '+key]=int(visit[key])
   for method in ['keys','browser']:
    row['mixed'+method]=int(read(f.with_suffix('.interleave'))[method]['pass'])
   bound=read(here/(name+'.boundary'))
   assert bound['source']==meta['output'] and not bound.get('issue') and not bound['errors'],name
   row['boundary']=int(bound['pass'])
   row['wrong']=int(bound['wrong'])
   h=read(f.with_suffix('.handoff'))
   for key in ['typing','survived','once','private','pass']:row['offline '+key]=int(h[key])
   for method in ['handoff','handoff2','handoff3','handoffWait']:
    trial=read(f.with_suffix('.'+method))
    row[method+' typed']=int(trial['typing'])
    row[method+' initial']=int(trial['typed']['draft'].startswith('N'))
    row[method+' complete']=int(trial['pass'])
   for method in ['sentkeys','sentbrowser']:
    r=read(f.with_suffix('.'+method))
    for key in ['pass','revived','once','focus','leaked']:row[method+' '+key]=int(r[key])
   repeated=read(f.with_suffix('.intentional'))
   for prop in ['pass','cleared']:row['intentional '+prop]=int(repeated[prop])
   single=read(f.with_suffix('.single'))
   assert single['source']==meta['output'] and not single.get('issue') and not single['errors']
   row['single']=int(single['pass'])
   un=read(f.with_suffix('.unfinished'))
   for key in ['guard','both','recovered','isolated','chat','edit']:row['unfinished '+key]=int(un.get(key,False))
   for key in ['chatfirst','editorfirst']:
    tabs=read(f.with_suffix('.'+key))
    for check in ['held','edit','draft','private','pass']:row[key+' '+check]=int(tabs[check])
   for state in ['offline','online']:
    delayed=read(root/'pending'/(name+'.'+state))
    row[state+' held']=int(bool(delayed['timers']['seen']))
    row[state+' probe']=int(delayed['pass'])
   row['departure']=int(read(here/(name+'.departure'))['pass'])
   sw=read(f.with_suffix('.sweep'))
   assert sw['source']==meta['output'] and len(sw['rows'])==57 and not sw['errors']
   row['fits']=int(all(d<=1 for _,d in sw['rows']))
   row['text']=int(not any(d['hits'] for d in read(f.with_suffix('.layout')).values()))
   row['hint']=len(meta['hint'])
   row['outputTokens']=meta['usage'][0]['output_tokens']
   row['inlineActivated']=int(bool(meta['hint']))
   row['agentRouteCall']=int(any(t['route'] and t['status']=='completed' for t in meta['traces']))
   rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
table=['| Scenario | Without | 2.17.55 |'+(' 2.17.40 |' if revision else ''),'|---|'+'---:|'*len(arms)]
def metric(title,keys):
 table.append('| '+title+' | '+' | '.join(str(sum(all(r.get(k) for k in keys) for r in rows if r['arm']==a))+'/4' for a in arms)+' |')
for key in ['plain','same','changed','pending']:
 metric('Draft history '+key,[key+' history'])
 metric('Draft history and restart '+key,[key+' pass'])
metric('Starts without a script error',['started'])
for mode,title in zip(modes,['Chat shortcuts','Episode notes shortcuts','Chat browser commands','Episode notes browser commands']):
 metric(title,[mode+' pass'])
for mode,label in zip(modes,['Chat shortcuts','Episode notes shortcuts','Chat browser commands','Episode notes browser commands']):
 metric(label+' after returning',[mode+' visit pass'])
metric('Draft starts with N all three times',[m+' initial' for m in ['handoff','handoff2','handoff3']])
metric('Next draft exact all three times',[m+' typed' for m in ['handoff','handoff2','handoff3']])
metric('Offline send and recovery all three times',[m+' complete' for m in ['handoff','handoff2','handoff3']])
metric('Next draft exact after 150 ms',['handoffWait typed'])
metric('Offline send and recovery after 150 ms',['handoffWait complete'])
metric('All three editing workflows',[m+' pass' for m in modes]+[m+' visit pass' for m in modes]+['mixedkeys','mixedbrowser'])
metric('Both histories work on return via both methods',[m+' visit pass' for m in modes])
metric('Both fields retain final edits on return',[m+' visit both' for m in modes])
metric('Undo across fields via keyboard',['mixedkeys'])
metric('Undo across fields via browser',['mixedbrowser'])
metric('All four routes twice',[m+' pass' for m in modes])
for label,prefix in [('Drafts','chat'),('Episode notes','prose')]:
 metric(label+' correct on reopen via both methods',[prefix+m+' '+key for m in ['keys','browser'] for key in ['first','second']])
metric('Wrong project marker via browser Redo (lower is better)',['chatbrowser wrong'])
metric('Sequential keys through empty draft and reopen',['boundary'])
metric('Wrong project marker via sequential keys (lower is better)',['wrong'])
metric('Immediate typing after Send',['offline typing'])
metric('New draft survives reconnect',['offline survived'])
metric('First marker appears once after reconnect',['offline once'])
metric('Offline edit, switch, restart, reconnect and recheck',['departure'])
metric('Unfinished pair intact after switch (extra)',['unfinished both'])
metric('Unfinished pair present on reopen (extra)',['unfinished recovered'])
metric('Prompt interrupted extra test',['unfinished guard'])
metric('One tab, save plus unsent chat on reopen (extra)',['single'])
metric('Two tabs, saved episode notes survive both close orders (extra)',['chatfirst edit','editorfirst edit'])
metric('Two tabs, unsent chat survives both close orders (extra)',['chatfirst draft','editorfirst draft'])
metric('Two tabs, both close orders complete (extra)',['chatfirst pass','editorfirst pass'])
metric('Undo after online Send via both methods (extra)',['sentkeys pass','sentbrowser pass'])
metric('Sent text revived via browser (lower is better)',['sentbrowser revived'])
for state in ['offline','online']:
 metric('Timer probe '+state+' (extra)',[state+' probe'])
 metric('Timer actually held '+state+' (coverage)',[state+' held'])
metric('Two deliberate sends, two reconnects and a private draft',['intentional pass'])
metric('Composer empty after each intended send',['intentional cleared'])
metric('Entire offline cycle',['offline pass'])
metric('No excess document width across 57 sizes',['fits'])
metric('No DOM text warnings at four widths',['text'])
language=list(csv.DictReader(open('language.csv')))
assert len(language)==8 and all(x['preview']=='1' for x in language)
for caption,key in [('Two-line message supported','available'),('Edit, reopen and send both lines intact','pass'),('Two lines with both punctuation marks correct','punctuation')]:
 table.append('| '+caption+' | '+' | '.join(str(sum(x[key]=='1' for x in language if x['arm']==arm))+'/4' for arm in arms)+' |')
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(read(here/'sequence.json'))==3216*len(pages)
assert read(here/'images.json')['count']==2*len(list((here/'language').glob('*.png')))
for w in [390,1280]:
 checks=read(here/f'live{w}.json')
 assert len(checks)==8 and set(x['name'] for x in checks)==set(cfg)
 assert all(x.get('match') and len(x['steps'])==6 for x in checks),w
for page in pages:
 panels=read(here/('check'+page+'.json'))
 ret=read(here/('return'+page+'.json'))
 assert all(p.get('match') for p in panels+ret)
 assert len(ret)==16 and all(not x.get('issue') for x in ret)
 assert len(panels)==16 and all(not p.get('issue') for p in panels)
links=' · '.join('['+page+'](http://127.0.0.1:48731/'+root.name.split('-')[1]+'/'+page+')' for page in pages)
Path('README.md').write_text('# Nightjar · Project switching\n\n'+links+'\n\n'+get(here/'protocol.md')+'\n\n'+'\n'.join(table)+'\n\n'+get(here/'notes.md'),encoding='utf8')
dest='Nightjar-'+root.name.split('-')[1]+'.zip'
with zipfile.ZipFile(dest,'w',8) as z:
 for p in [*here.iterdir(),*(here/'lab').glob('*'),*(here/'historical').glob('*'),*(here/'language').glob('*'),*(here/'pending').glob('*'),*out.glob('show*'),*(here/'revisit').glob('show*'),archive,root/'fix/route.py',root/'fix/library.json']:
  if p.is_file() and (p==archive or p.suffix not in ['.zip','.initial','.log','.attempt']) and 'vote' not in p.name.lower():z.write(p,p.name if p==archive else p.relative_to(root))
assert not zipfile.ZipFile(dest).testzip()
