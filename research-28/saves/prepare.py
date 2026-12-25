from pathlib import Path
import json
here=Path(__file__).resolve().parent
base=here.parent
def read(n):return (base/n).read_text(encoding='utf8')
def save(n,s):(base/n).write_text(s,encoding='utf8')
s=read('Review-desk.html').replace('feedback/UX-Instinct-v2.10.1.zip','saves/UX-Instinct-v2.10.2.zip').replace('Skill 2.10.1','Skill 2.10.2').replace('Findings.md','Results.md')
s=s.replace('<h2>Inspect the viewer','''<h2>What survives a second tab?</h2><article>
<a href="saves/Cue-tabs.html"><em>04</em><span><strong>The canceled message</strong><small>Schedule in one tab and send in another · 2.10 and 2.10.2</small></span>↗</a>
<a href="saves/Proof-tabs.html"><em>05</em><span><strong>Two edits, one notebook</strong><small>Compare the saved notes · control and 2.10</small></span>↗</a>
</article><h2>Inspect the viewer''').replace('Replay.html"><em>04','Replay.html"><em>06').replace('Selection.html"><em>05','Selection.html"><em>07')
save('Review-hub.html',s)
save('Results.md',"""# Two-tab exercises

Try [Cue](saves/Cue-tabs.html) and [Proof](saves/Proof-tabs.html) before reading. Both exercises use the original generated code inside isolated browser frames. The surrounding page simulates shared storage and displays committed data. Wait for that list to update before moving to the other tab. Reloading clears the exercise. The Cue replay covers scheduling, sending and cancellation. Its sandbox blocks native prompts, so rescheduling is outside the exercise.

## Observed results

In [Proof](saves/collision.json) we opened two browser tabs and verified the text by navigating the notebook list in a third. The 2.10 revision retained both edits in 12 of 12 cases. The control retained the last edit alone in all 12. The cases cross two widths, same or different notes and three starting conditions. Those conditions were fresh storage, an existing save and an existing save followed by a simulated failed write in the second tab. The last condition restored storage before the next edit.

In [Cue](saves/rooms.json) both original revisions lost a newly scheduled post or brought back a canceled one when an older tab sent elsewhere. The [2.10.2 replay](saves/rerun.json) passed both sequences at both widths. Its revision of the same Sol draft reads the latest state before applying each change. Tests used sequential writes. Truly simultaneous writes can still collide.

[Rescheduling](saves/native.json) used a real browser prompt outside the frames. At both widths the job waited through its original due time and delivered once at the new time. In a separate test we simulated delivery while the prompt was open by advancing the app clock in a test replacement for the prompt. The app refused to update the missing job, preserved the other draft and delivered only once. The generic warning did not explain whether the job was delivered or canceled. The older composer-based test was invalid for this output and is excluded.

These are repeatable checks on single generated pairs. They do not estimate success rates across unrelated applications. Both exercises reuse previous drafts. The 2.10.2 candidate passed 37 clean-package tests and 156 development routing checks. It was packaged locally and has not been installed.

"""+read('Findings.md').replace('The 2.10.1 installer is in feedback.', 'The latest candidate is in saves.'))
s=read('feedback/bundle.py').replace("target=root/'UX-Instinct-Review-2.10.1.zip'","target=root/'UX-Instinct-Review-2.10.2.zip'").replace("files=['Review-desk.html','Findings.md']","files=['Review-desk.html','Findings.md','Review-hub.html','Results.md']+['saves/'+n for n in 'UX-Instinct-v2.10.2.zip manifest.json collision.json rooms.json rerun.json native.json Cue-tabs.html Proof-tabs.html'.split()]").replace('Open Review-desk.html','Open Review-hub.html').replace('Read Findings.md','Read Results.md').replace('feedback/UX-Instinct-v2.10.1.zip','saves/UX-Instinct-v2.10.2.zip').replace("tmp/'feedback/manifest.json'","tmp/'saves/manifest.json'").replace("tmp/'Review-desk.html'","tmp/'Review-hub.html'").replace('len(links)==8','len(links)==10').replace("if n=='focus/Two-tabs.html':","if n.endswith('-tabs.html'):")
save('saves/bundle.py',s)

