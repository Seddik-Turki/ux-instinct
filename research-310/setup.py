from pathlib import Path
import sys
src=Path('../research-307')
for f in ['brief.txt','host.py','study.py','component.py','visual.html','visual.js','visual_test.py','verify.py','toolbar.py','toolbar.js','monitor.py','scout.py','bench.py','test.py','common.py','costs.py','responsive.py','report.py','replay.js','replay.html','traces.py','compare.py','ballot_test.py','frames.py']:
 s=(src/f).read_text(encoding='utf8').replace('307','310').replace('research-306','research-309').replace('2.17.71','2.17.72').replace('070581246165cbfa4c910fead41d9a5a8bebd475942e43e9ba5818c686026380','6eb471167e152ef0e56b5b414e972782b3239d1d1d53a8aedd86ddc85deee121')
 if f=='brief.txt':assert s==(src/f).read_text(encoding='utf8')
 if f=='compare.py':s=s.replace('Four fresh pairs.', 'Follow-up using the four baseline apps from round 307.').replace('Round 310 · Canopy','Round 310 · Canopy follow-up')
 if f=='study.py':s=s.replace(' stem=out/'," if arm=='control':raise RuntimeError('Controls are imported only')\n stem=out/")
 Path(f).write_text(s,encoding='utf8')
Path('connected').mkdir()
Path('protocol.md').write_text((src/'protocol.md').read_text().replace('A fresh single brief, two runs per arm and model.', 'Development follow-up. Reuse all four original control outputs and results byte for byte from study 307. Run two fresh assisted outputs per model using 2.17.72.').replace('2.17.71','2.17.72').replace('Alternate generation order, ','Same frozen prompt and scenario, ').replace('Do not pool with Daybreak.', 'Do not pool repeated controls or treat this as independent held-out testing.'))
exec('import zipfile,subprocess,json\nfrom study import *\n'+(src/'stage.py').read_text().split('from study import *\n')[-1])
