from pathlib import Path
base=Path('../research-419')
for module in ('adapter arrows allFull audit ballot_test calibrate common compare frames gallery_build identify inventory live_tab motion natural overlap preview probe responsive restart score smoke special steps survey adjust live_edit extra_audit reorbit boundary').split():
 p=Path(module+'.py')
 s=(base/p).read_text(encoding='utf8').replace('419','423')
 if module=='identify':s=s.replace('paths=[out]',"paths=[out,root.parent/'research-419/outputs']")
 if module=='gallery_build':
  s=s.replace("return root/'smoke'", "return f.parent.parent/'smoke'").replace("name='423'","name=base.name[-3:]").replace("root/'layout'","base/'layout'").replace("    src=out","""    src=out
    if arm=='control':
     src=root.parent/'research-419/outputs'
     if page=='Revision':arm='nudge'""").replace("['Review']:publish","['Review','Revision']:publish")
 if module=='ballot_test':s=s.replace("['Review']","['Review','Revision']")
 if module in ['steps','live_tab','allFull']:
  s=s.replace('with sync_playwright() as pw:',"""revision='Revision' in sys.argv
if revision:url=url.replace('/Review','/Revision')
with sync_playwright() as pw:""").replace("Path('","Path(('old-' if revision else '')+'")
 if module=='live_tab':s=s.replace('n=identify(p).stem',"""source=identify(p);n=source.stem
   cfg[n]=read(source.parent.parent/'selectors.json')[n]""")
 p.write_text(s,encoding='utf8')
for p in [*base.glob('*.js'),base/'allowed.json',base/'failures.json']:
 Path(p.name).write_bytes(p.read_bytes())
for name in ('grips','selectors'):
 p=Path(name+'.json')
 if not p.exists():p.write_text('{}')
