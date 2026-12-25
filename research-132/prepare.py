from pathlib import Path
import shutil,json
parent=Path('../research-128')
for name in 'common exercise frames probe supplement traverse queued workflow scale twotabs movement rapid inspect_ui opaque layout scan select_app compare replay.js replay.html check_sequence live live_send samples preview child-storage.js report summary startup monitor batch hitDraft'.split():
 if '.' not in name:name+='.py'
 s=(parent/name).read_text(encoding='utf8')
 if name in ['compare.py','check_sequence.py','live.py','live_send.py','report.py']:s=s.replace('/128/','/132/').replace('128-','132-').replace('Round 128','Round 132').replace('2.17.22','2.17.23').replace('Inkroom-128','Inkroom-132')
 if name=='queued.py':s=s.replace("if name=='show2-astra-nudge':","if cfg[name].get('keyboardFallback'):")
 if name=='samples.py':s=s.replace("if read(f.with_suffix('.dom'))['1280']['errors'] and f.stem=='show1-sol-nudge':","if read(root/'selectors.json')[f.stem].get('startupError'):")
 if name=='compare.py':s=s.replace("research-122","research-128").replace("[('Review','control')]","[('Review','control'),('Revision','prior')]")
 if name=='batch.py':s=s.replace('len(done)<4','len(done)<2').replace('if sys.argv[1] in k','if k.endswith("nudge") and sys.argv[1] in k')
 if name=='monitor.py':s=s.replace('len(files)==8','len(files)==12')
 if name=='check_sequence.py':s=s.replace("['Review']","['Review','Revision']").replace('==384','==768')
 if name=='report.py':s=s.replace("root/'before-route.json',",'').replace('==384','==768')
 Path(name).write_text(s,encoding='utf8')
cfg={}
for k,v in json.loads((parent/'selectors.json').read_text()).items():
 new=k.replace('nudge','prior')
 cfg[new]=v
 for f in (parent/'outputs').glob(k+'.*'):
  if f.suffix!='.attempt':shutil.copyfile(f,Path('outputs')/f.name.replace(k,new))
Path('selectors.json').write_text(json.dumps(cfg,indent=2))

