from pathlib import Path
import json
here=Path(__file__).resolve().parent
base=here.parent
def read(n):return (base/n).read_text(encoding='utf8')
def save(n,s):(base/n).write_text(s,encoding='utf8')
s=read('Review-hub.html').replace('saves/UX-Instinct-v2.10.2.zip','labels/UX-Instinct-v2.10.5.zip').replace('Skill 2.10.2','Skill 2.10.5').replace('Results.md','Validation.md')
s=s.replace('<h2>Inspect the viewer','''<h2>Find the restored text</h2><article>
<a href="labels/Proof.html"><em>06</em><span><strong>Return to the notebook</strong><small>Control and 2.10.5 · one draft, two revisions</small></span>↗</a>
<a href="idle/Proof.html"><em>07</em><span><strong>Earlier editor replay</strong><small>Same control and 2.10.4 · compare how you find a copy</small></span>↗</a>
</article><h2>Inspect the viewer''').replace('Replay.html"><em>06','Replay.html"><em>08').replace('Selection.html"><em>07','Selection.html"><em>09')
save('Index.html',s)
s=read('saves/bundle.py').replace("target=root/'UX-Instinct-Review-2.10.2.zip'","target=root/'UX-Instinct-Review-2.10.5.zip'").replace('for folder,items in',"""files+=['Index.html','Validation.md','saves/interleave.json','writes/proof-overlap.json','idle/caret.json','idle/collision.json','idle/burst.json','labels/UX-Instinct-v2.10.5.zip','labels/manifest.json']
for sub in ['idle','labels']:
 files.extend(sub+'/'+item for item in ['Proof.html','proof-overlap.json','reopen.json','gallery-check.json'])
for folder,items in""").replace('Open Review-hub.html','Open Index.html').replace('Read Results.md','Read Validation.md').replace('saves/UX-Instinct-v2.10.2.zip','labels/UX-Instinct-v2.10.5.zip').replace("tmp/'saves/manifest.json'","tmp/'labels/manifest.json'").replace("tmp/'Review-hub.html'","tmp/'Index.html'").replace('len(links)==10','len(links)==12')
save('labels/bundle.py',s)

