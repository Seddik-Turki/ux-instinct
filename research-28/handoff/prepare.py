from pathlib import Path
root=Path(__file__).resolve().parent
base=root.parent
s=(base/'Index.html').read_text(encoding='utf8').replace('labels/UX-Instinct-v2.10.5.zip','handoff/UX-Instinct-v2.10.6.zip').replace('Skill 2.10.5','Skill 2.10.6').replace('Validation.md','Evidence.md')
s=s.replace('<article>\n<a href="actions/',"""<article>
<a href="handoff/Replay.html"><em>NEW</em><span><strong>Switch and return</strong><small>Hold a send in Cue or rotate a selected object in Cutaway · 2.10.5 and 2.10.6</small></span>↗</a>
<a href="labels/Model-AB.html"><em>NEW</em><span><strong>Three updated apps</strong><small>Same three controls and 2.10.5 · includes the Proof replay below</small></span>↗</a>
</article><h2>Original trials</h2><article>
<a href="actions/""")
assert 'handoff/Replay' in s
(base/'Review-lab.html').write_text(s,encoding='utf8')
s=(base/'labels/bundle.py').read_text(encoding='utf8').replace("target=root/'UX-Instinct-Review-2.10.5.zip'","target=root/'UX-Instinct-Review-2.10.6.zip'").replace('for folder,items in',"""files+=['Review-lab.html','Evidence.md']
files+=['labels/'+n for n in 'Model-AB.html all-check.json cue-overlap.json native.json rerun.json queue-return.json orbit.json drift.json'.split()]
files+=['handoff/'+n for n in 'Replay.html retry-check.json screen.json queue-return.json identical.json previous-identical.json cue-overlap.json rerun.json museum-partial-results.json orbit.json drift.json manifest.json UX-Instinct-v2.10.6.zip'.split()]
for folder,items in""").replace('Open Index.html','Open Review-lab.html').replace('Read Validation.md','Read Evidence.md').replace('in labels/UX-Instinct-v2.10.5.zip','in handoff/UX-Instinct-v2.10.6.zip').replace("tmp/'labels/UX-Instinct-v2.10.5.zip'","tmp/'handoff/UX-Instinct-v2.10.6.zip'").replace("tmp/'labels/manifest.json'","tmp/'handoff/manifest.json'").replace("tmp/'Index.html'","tmp/'Review-lab.html'").replace('len(links)==12','len(links)==14').replace("'Review.html':10","'Review.html':10,'handoff/Replay.html':2,'labels/Model-AB.html':3")
(root/'bundle.py').write_text(s,encoding='utf8')

