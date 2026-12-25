from pathlib import Path
import json,shutil
prev=Path('../research-132')
assert not Path('selectors.json').exists()
for name in 'common exercise frames probe supplement traverse queued workflow scale twotabs movement rapid inspect_ui opaque layout scan select_app compare replay.js replay.html check_sequence live live_send samples preview child-storage.js report summary startup monitor batch hitDraft heights small ime_trace ballot_test'.split():
 if '.' not in name:name+='.py'
 s=(prev/name).read_text(encoding='utf8')
 s=s.replace('/132/','/135/').replace("'132/","'135/").replace("132-'+","135-'+").replace('Round 132','Round 135').replace('Inkroom-132','Inkroom-135').replace('research-128','research-132').replace('2.17.23','2.17.24').replace('2.17.22','2.17.23')
 if name=='ballot_test.py':s=s[:s.index(' expected=')]+""" exec(s.replace('89/Review','135/'+page))
"""
 if name=='ime_trace.py':s=s.replace("if not name.endswith('nudge'):continue","if cfg[name].get('startupError') or (len(sys.argv)>1 and sys.argv[1] not in name):continue").replace('  rows=[]',"  if f.with_suffix('.trace').exists():continue\n  matches(f)\n  rows=[]")
 if name=='batch.py':s=s.replace("'rapid','hitDraft'","'ime_trace','rapid','hitDraft'")
 if name=='small.py':s=s.replace('  with application(b,f,390)',"  matches(f)\n  with application(b,f,390)")
 Path(name).write_text(s,encoding='utf8')
cfg={}
for k,v in json.loads((prev/'selectors.json').read_text()).items():
 if k.endswith('prior'):continue
 new=k.replace('nudge','prior')
 cfg[new]=v
 for f in (prev/'outputs').glob(k+'.*'):
  if f.suffix not in ['.attempt','.focus','.binding']:shutil.copyfile(f,Path('outputs')/f.name.replace(k,new))
Path('selectors.json').write_text(json.dumps(cfg,indent=2))
