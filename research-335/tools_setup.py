from pathlib import Path
base=Path('../research-319')
for name in 'common.py workflow.py probe.py choices.py inside.py scout.py fit_report.py inspect_build.py responsive.py toolbar.js toolbar.py watch.py ballot_test.py compare.py verify.py note.py peer.js stale.py audit.py after_send.py scores.py costs.py overflow.py measure.py lab.html lab.js visual.html visual.js child-storage.js preview.py frames.py labtest.py preflight.py visual_test.py'.split():
 s=(base/name).read_text(encoding='utf8').replace('319','335').replace('Loom','Flytower').replace('Tidal','Lantern').replace('Ochre','Marble').replace('description','script') if name=='compare.py' else (base/name).read_text(encoding='utf8').replace('319','335').replace('Loom','Flytower').replace('Tidal','Lantern').replace('Ochre','Marble')
 if name=='frames.py':
  s=s[:s.index(' allowed=')]+' allowed=[]\n'+s[s.index(' allowed += [s.replace'):]
 if name=='preview.py':s=s.replace(' from bridge import bridge\n','').replace('render(bridge(raw))','render(raw)')
 if name=='verify.py':s=s.replace("p.keyboard.insert_text('Lime", "p.keyboard.insert_text('Lime")
 if name in ['lab.html','lab.js','visual.html','visual.js']:
  s=s.replace('Description','Script').replace('description','script')
 path=Path(name)
 if not path.exists():path.write_text(s,encoding='utf8')
if not Path('selectors.json').exists():Path('selectors.json').write_text('{}')
