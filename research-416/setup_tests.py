from pathlib import Path
src=Path('../research-414')
for name in ('adapter arrows allFull audit ballot_test calibrate common compare frames gallery_build identify inventory live_tab motion natural overlap preview probe responsive restart score smoke special steps survey adjust').split():
 p=Path(name+'.py')
 s=(src/p).read_text(encoding='utf8').replace('414','416')
 if name=='identify':s=s.replace('paths=[out]',"paths=[out,root.parent/'research-414/outputs']")
 if name=='gallery_build':
  s=s.replace("return root/'smoke'", "return f.parent.parent/'smoke'").replace("name='416'","name=base.name[-3:]").replace("root/'layout'","base/'layout'").replace("    src=out","""    src=out
    if arm=='control':
     src=root.parent/'research-414/outputs'
     if page=='Revision':arm='nudge'""").replace("['Review']:publish","['Review','Revision']:publish")
 if name=='ballot_test':s=s.replace("['Review']","['Review','Revision']")
 if name in ['steps','live_tab','allFull']:
  s=s.replace('with sync_playwright() as pw:',"""revision='Revision' in sys.argv
if revision:url=url.replace('/Review','/Revision')
with sync_playwright() as pw:""").replace("Path('","Path(('old-' if revision else '')+'")
 if name=='live_tab':s=s.replace('n=identify(p).stem',"""source=identify(p);n=source.stem
   cfg[n]=read(source.parent.parent/'selectors.json')[n]""")
 p.write_text(s,encoding='utf8')
for p in [*src.glob('*.js'),src/'allowed.json',src/'failures.json']:
 Path(p.name).write_bytes(p.read_bytes())
for name in ('grips','selectors'):
 p=Path(name+'.json')
 if not p.exists():p.write_text('{}')

