from study import *
source=root.parent/'research-142'
assert get(source/'brief.txt')==get(root/'brief.txt')
for f in source.iterdir():
 if f.suffix not in ('.py','.js','.html') or f.stem in 'Review Revision study host prepare add_chat adapters collect origin split_live merge_live repair_live'.split():continue
 s=get(f).replace("name=='show1-sol-nudge'","cfg[name].get('panes')")
 if f.stem in ['compare','report','ballot_test','live','check_sequence']:
  s=s.replace('142/','145/').replace('142-','145-').replace('Round 142','Round 145').replace('research-139','research-142').replace('2.17.26','2.17.27').replace('2.17.25','2.17.26').replace('Glasshouse-142','Glasshouse-145')
 if f.stem=='report':
  s=s.replace("arms=['control'", """tests['Combined recovery and chat history']=tests['Recovery across layouts']+' chatundo.both'
arms=['control'""").replace("root/'origin.json',","")
 if f.stem=='sequential':s=s.replace("if cfg[name].get('startupError'):","if cfg[name].get('startupError') or (len(sys.argv)>1 and sys.argv[1] not in name):")
 if f.stem=='batch':
  s=s.replace("if len(done)==2:break","if len(done)==1:break").replace("['probe','movement'","['chat_history','sequential','probe','movement'")
 Path(f.name).write_text(s,encoding='utf8')
cfg={}
for k,v in read(source/'selectors.json').items():
 if k.endswith('prior'):continue
 target=k.replace('nudge','prior')
 if k=='show1-sol-nudge':v['panes']=True
 cfg[target]=v
 for f in (source/'outputs').glob(k+'.*'):
  if f.suffix in ['.invalid','.attempt']:continue
  dest=out/f.name.replace(k,target)
  if not dest.exists():shutil.copyfile(f,dest)
  assert dest.read_bytes()==f.read_bytes()
if not Path('selectors.json').exists():Path('selectors.json').write_text(json.dumps(cfg,indent=2))

