from study import *
prev=root.parent/'research-119'
old=read(prev/'selectors.json')
cfg=read(root/'selectors.json') if Path('selectors.json').exists() else {}
for f in (prev/'outputs').glob('show*.html'):
 meta=read(f.with_suffix('.json'))
 assert sha(f.read_bytes())==meta['output']
 dest=out/f.name.replace('nudge','prior')
 cfg[dest.stem]=old[f.stem]
 for suffix in ['.html','.json','.history','.native','.recover','.ime','.send','.cross','.queued','.dom']:
  dest.with_suffix(suffix).write_bytes(f.with_suffix(suffix).read_bytes())
Path('selectors.json').write_text(json.dumps(cfg,indent=2))
for n in ['preview.py','live.py','bridge.js','ballot_test.py','preview_test.py']:
 s=get(prev/n)
 if n=='preview.py':s=s.replace("show2-astra-nudge","show2-astra-prior")
 if n=='live.py':
  s=s.replace('/119/Review\'','/121/\'+sys.argv[1]').replace("Path('live.json')","Path('live'+sys.argv[1]+'.json')")
 if n=='ballot_test.py':s=s.replace("['Review']","['Review','Revision']").replace('119/','121/')
 Path(n).write_text(s,encoding='utf8')

