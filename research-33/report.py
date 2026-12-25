from metrics import root,read,csv,json,main
main()
records={}
for row in csv.DictReader((root/'matrix.csv').open(encoding='utf8')):
 n,m=row['app'],row['reviser']
 key=n+'-'+m
 if not all((root/'pilot'/(key+'-'+a+'.json')).exists() for a in ('skill','control')):continue
 draft=n+('-sol' if n in ('soundcheck','errata') else '-astra')+'-draft'
 block=records.setdefault(key,dict(title=n.title()+' · '+m.title(),files=dict(draft=draft,control=key+'-control',skill=key+'-skill'),actions=[],drift={}))
 block['actions'].append(dict(action=row['action'],source=row['source'],**{w:[row['control'+w],row['skill'+w]] for w in ['390','1280']}))
for row in read('drift.json'):
 key=row['name']+'-'+row['model']
 if key in records:records[key]['drift'].setdefault(row['width'],{})[row['arm']]=row['percent']
for key,d in records.items():
 for w in (390,1280):
  assert set(d['drift'][w])=={'control','skill'}
  for stem in d['files'].values():assert (root/'pilot'/(stem+str(w)+'.png')).exists()
template=(root/'report.template.html').read_text(encoding='utf8')
(root/'Results.html').write_text(template.replace('__DATA__',json.dumps(list(records.values())).replace('<',r'\u003c')),encoding='utf8')
print('Included',list(records))

