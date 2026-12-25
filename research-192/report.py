from transfer import *
import zipfile,statistics
from samples import samples
rows=[]
for name in sorted(cfg):
 f=out/(name+'.html')
 meta=matches(f)
 evidence=samples(f)
 arm=name.split('-')[-1]
 row=dict(build=name,arm=arm,model=meta['model'])
 for mode in modes:
  records=[read(here/(name+'.'+rep+'.'+mode)) for rep in ['one','two']]
  for k in ['history','return','first','second','private','pass']:
   row[mode+' '+k]=int(all(r[k] for r in records))
  row[mode+' consistent']=int(records[0]['steps']==records[1]['steps'])
 for extra in ['detail.chatkeys','detail.chatbrowser','type.chatkeys']:
  r=read(here/(name+'.'+extra))
  row[extra+' safe']=int(all(r[k] for k in ['first','second','return','private','focus']) and not any(v['amber'] for v in r['detail'] if v['screen']=='Second') and r['detail'][4]['prefix']==second and r['detail'][1]['prefix']!=second)
  row[extra+' pass']=int(r['pass'])
  row[extra+' wrong thread']=int(any(v['amber'] for v in r['detail'] if v['screen']=='Second'))
  row[extra+' wrong after reopen']=int(r['detail'][-1]['amber']>0)
  row[extra+' private']=int(r['private'])
 boundary=read(here/(name+'.boundary'))
 assert boundary['source']==meta['output'] and not boundary.get('issue') and not boundary['errors'] and boundary['empty'],name
 row['boundary']=int(boundary['pass'])
 row['leak']=int(boundary['wrong'])
 rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
table=['| Scenario | Without | 2.17.38 | 2.17.39 |','|---|---:|---:|---:|']
def metric(title,keys):
 table.append('| '+title+' | '+' | '.join(str(sum(all(r[k] for k in keys) for r in rows if r['arm']==a))+'/4' for a in ['control','prior','nudge'])+' |')
for mode,label in zip(modes,['Chat via shortcuts','Essay via shortcuts','Chat via browser commands','Essay via browser commands']):
 metric(label,[mode+' pass'])
metric('Both fields and both input methods',[m+' pass' for m in modes])
metric('Both essays recovered after browser commands',['essaybrowser first','essaybrowser second'])
metric('Both drafts recovered after browser commands',['chatbrowser first','chatbrowser second'])
metric('No text posted in sampled transcripts',[m+' private' for m in modes+['detail.chatkeys','detail.chatbrowser','type.chatkeys']])
metric('Sequential keys, exact single-step grouping',['type.chatkeys pass'])
metric('Sequential keys, correct recovery allowing different grouping',['type.chatkeys safe'])
metric('Wrong thread text observed with sequential keys (lower is better)',['type.chatkeys wrong thread'])
metric('Wrong thread text after reopening with sequential keys (lower is better)',['type.chatkeys wrong after reopen'])
metric('Wrong thread text after reopening with browser commands (lower is better)',['detail.chatbrowser wrong after reopen'])
metric('Sequential keys through empty history and reopen',['boundary'])
metric('Wrong thread marker across empty history (lower is better)',['leak'])
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(read(here/'sequence.json'))==2816
for page in ['Review','Revision']:
 panels=read(here/('check'+page+'.json'))
 assert len(panels)==16 and all(not p.get('issue') for p in panels)
Path('README.md').write_text('# Marquee · Undo after switching screenings\n\n[Without vs current](http://127.0.0.1:48731/192/Review) · [Previous vs current](http://127.0.0.1:48731/192/Revision)\n\n'+get(here/'protocol.md')+'\n\n'+'\n'.join(table)+'\n\n'+get(here/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Transfer-192.zip','w',8) as z:
 for p in here.iterdir():
  if p.is_file() and p.suffix not in ['.zip','.initial','.log'] and 'vote' not in p.name.lower():z.write(p,p.name)
 for n in cfg:z.write(out/(n+'.html'),'originals/'+n+'.html')
assert not zipfile.ZipFile('Transfer-192.zip').testzip()
