from pathlib import Path
base=Path('../research-423')
files='''common.py inventory.py survey.py frames.py overlap.py overlap.js probe.py motion.py smoke.py restart.py arrows.py audit.py extra_audit.py boundary.py sent.py send_audit.py score.py gallery_build.py preview.py adapter.py child-storage.js responsive.py compare.py toolbar.js peer.js visual.js identify.py natural.py live_tab.py live_edit.py ballot_test.py steps.py allFull.py responsive_full.py'''.split()
for f in files:
 s=(base/f).read_text(encoding='utf8')
 if f in ('sent.py','send_audit.py'):s=s.replace("[root.parent/'research-419',root]","[root]")
 if f=='probe.py':
  s=s.replace("from special import one","").replace("return one(p,n) if cfg[n].get('single') else ","return ")
  s=s.replace(".strip().split()[0]",".strip().split()[0]") 
 if f=='gallery_build.py':
  a=s.index("    if arm=='control':");b=s.index("    f=src/",a)
  s=s[:a]+s[b:]
  s=s.replace("['Review','Revision']","['Review']").replace("lamp423","paper427").replace("Lantern · Stained glass","Folio · Paper scenes").replace("Try both screens and orbit the stage.","Try both flaps and orbit the book.").replace("Switch installations","Switch spreads").replace("Tidepool","Night Market").replace("Afterglow","Low Tide").replace("wall label","story passage").replace("guide script","production notes").replace("first screen","first flap").replace("+' screen'","+' flap'").replace("Glass 1","Flap 1").replace("Glass 2","Flap 2").replace("Label {marks(a)} · Script","Story {marks(a)} · Notes").replace("['Label','Script','Chat']","['Story','Notes','Chat']").replace("Label {len(d['values'][0])} chars · Script","Story {len(d['values'][0])} chars · Notes")
 if f=='identify.py':s=s.replace("[out,root.parent/'research-419/outputs']","[out]").replace("el.evaluate('e=>e.previewSource').replace('__SAVED__','[]',1)","el.get_attribute('srcdoc')")
 if f=='compare.py':s=s.replace('Lantern','Folio')
 if f=='ballot_test.py':s=s.replace("['Review','Revision']","['Review']")
 if f in ['compare.py','live_tab.py','steps.py','ballot_test.py']:s=s.replace('423','427')
 if f.endswith('.py'):s=s.replace("launch(channel='msedge')","launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])")
 if Path(f).exists():continue
 Path(f).write_text(s,encoding='utf8')
for k in ['selectors','grips','failures','allowed']:
 p=Path(k+'.json')
 if not p.exists():p.write_text('[]' if k=='allowed' else '{}')

