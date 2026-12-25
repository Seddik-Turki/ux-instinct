from pathlib import Path
src=Path('../research-51')
def get(f):return (src/f).read_text(encoding='utf8')
def put(f,v):Path(f).write_text(v,encoding='utf8')
s=get('Start.html').split('<p>These are the starting drafts')[0].replace(' / &nbsp; 51',' / &nbsp; 58')+"""<p>These are the starting drafts. The review adds completed pairs as the study runs. Refresh to see more. The planned 12 pairs cover two models and two runs per app.</p>
<div class="grid"><figure><img src="pilot/press-astra-draft1280.png" alt="Book manuscript workspace"><figcaption>Quire · Chapter editor</figcaption></figure>
<figure><img src="pilot/sound-sol-draft1280.png" alt="Radio studio messaging workspace"><figcaption>Soundings · Channel search</figcaption></figure>
<figure><img src="pilot/stage-sol-draft1280.png" alt="Miniature theatre with a red chair"><figcaption>Blocking · 3D staging</figcaption></figure></div></section>
<section><h2>Replay a conflict</h2><p><a href="Conflict.html">Open the recovered manuscript →</a> Two tabs changed the same word. Try to read both edits. Each pair starts from browser storage captured after closing the tabs. The second replay reverses the typing order.</p></section>
<details><summary>Open after voting</summary><p><a href="Ballots.html">Compare exported ballots</a><a href="../research-57/Compare.html">Inspect routing</a><a href="protocol.md">Read the study plan</a></p></details>
<footer>Keep your browser exports until you finish voting. The CSV includes the answer key. Review and recovery have separate ballots.</footer></main></html>"""
put('Start.html',s)
s=get('Ballots.html').replace("labels={'38'","labels={'58':'58 · New apps','58-recovery':'58 · Quire recovery','38'").replace('51-messages|51)','51-messages|51|58-recovery|58)').replace('49 or 51','49, 51 or 58').replace('(-forward|','(-order[01]|-forward|').replace("valid=id==='51-messages'","valid=id==='58'?['sound','press','stage']:id==='58-recovery'?['press']:id==='51-messages'").replace("(/-(forward|reverse)$/.test(trial)!==(id.endsWith('-recovery')))","(/-(forward|reverse)$/.test(trial)!==(id.endsWith('-recovery')&&id!=='58-recovery'))||(/-order[01]$/.test(trial)!==(id==='58-recovery'))")
put('Ballots.html',s)
s=get('ballot_check.py').replace("[(51,'Review'),(51,'Conflict'),(51,'Messages')]","[(58,'Review'),(58,'Conflict')]").replace('==3','==2')
put('ballot_check.py',s.replace(".nth(2).wait_for",".nth(1).wait_for").replace("('51','51-recovery','51-messages')","('58','58-recovery')"))

