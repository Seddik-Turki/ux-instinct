from pathlib import Path
base=Path('../research-356')
def getfile(f):return (base/f).read_text(encoding='utf8')
def put(f,s):Path(f).write_text(s,encoding='utf8')
assert not Path('freeze.json').exists()
put('protocol.md',getfile('protocol.md').replace('prospective transfer test','development follow-up').replace('2.17.88','2.17.90').replace('New controls.','Reuse identical control outputs from 356. Four new assisted calls. Prompt phrasing informed the router revision. Record measured outcomes and compare to 356 without treating shared controls as independent.'))
put('freeze.py',getfile('freeze.py').replace('354/UX-Instinct-v2.17.88','358/UX-Instinct-v2.17.90').replace('ffcaa52f2831e8be131a19fe2180aa016d18d485099b280d7683295658f00ec9','c16b020eda0c3e18fe64974f3b537fcd95b0735eca9f5383488b86f1aceba32a'))
for k in 'common.py workflow.py geometry.py scout.py text_test.py send_paths.py boundaries.py abrupt.py remote.py child-storage.js preview.py responsive.py toolbar.js peer.js visual.js sandbox.py rotate.py oblique.py arrows.py interrupt.py short.py frames.py check.py inspect_apps.py summary.py scene.py saved.py compare.py visual.html audit.py ballot_test.py steps_test.py live_tab.py'.split():
 put(k,getfile(k).replace('356', '359') if k in ['compare.py','steps_test.py','live_tab.py','ballot_test.py'] else getfile(k))
put('selectors.json','{}')
put('allowed.json','[]')
put('adapter.py','def adapt(f,s):return s\n')
exec(Path('freeze.py').read_text(encoding='utf8'))
