from pathlib import Path
import sys,json
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-518'))
from template import assemble
tasks={
 'screen':('Change just the left panel by five degrees and save a version.', 'Focus the left angle control. Press an arrow key once, then reverse it. Can you see the screen and value together while the right panel stays fixed?'),
 'wardrobe':('Start a reply, visit another room, then return and finish the message.', 'Type four lines in a draft. Choose one side and Landscape. Can you read your final line and reach Send?')
}
def page(records):
 for r in records:
  r['taskCheck']=1
  r['task'],r['directed']=tasks[r.pop('scenario')]
 s=assemble(records,525,'Design and discovery','Skill')
 pre,tail=s.split('const records=',1)
 data,post=tail.split('const ballotKey=',1)
 def replace(s,a,b):
  assert s.count(a)==1,(a,s.count(a))
  return s.replace(a,b)
 pre=replace(pre,'<details><summary>Try this interaction</summary><p id="help"></p></details>',(root/'task.html').read_text(encoding='utf8'))
 pre=replace(pre,'>Opening views</button>','>Recorded views</button>')
 post=replace(post,'function vote(){',(root/'task.js').read_text(encoding='utf8')+"\n$('startHints').onclick=startHints;\nfunction vote(){")
 post=replace(post,"$('log').textContent=ballots.filter","taskUI();$('log').textContent=ballots.filter")
 post=replace(post,"if(!ballots[index].behavior)return;ballots[index].seen=true;", "if(!ballots.every(secondComplete))return;ballots[index].seen=true;")
 post=replace(post,'interaction_after_reveal\'', 'interaction_after_reveal,first_A,first_B,instructions,prompted_A,prompted_B\'')
 post=replace(post,"v.behaviorSeen].join(',')","v.behaviorSeen,v.firstA,v.firstB,!!v.hint,v.promptedA,v.promptedB].join(',')")
 # Older servers do not accept discovery records. Fail visibly instead of losing answers.
 post=replace(post,'function taskAnswers(v){',"""window.addEventListener('DOMContentLoaded',()=>{
 if(typeof captureTasks==='undefined'){
  const btn=$('submitVote')
  if(btn)btn.remove()
  const warning=document.createElement('p')
  warning.textContent='Restart the review hub to enable task submission. Your local answers are still available in Export CSV.'
  warning.setAttribute('role','alert')
  document.querySelector('aside').append(warning)
  window.addEventListener('keydown',e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey))e.stopImmediatePropagation()},true)
 }
})
function taskAnswers(v){""")
 return pre+'const records='+data+'const ballotKey='+post
def fixture():
 source=(root.parent/'research-518/Review.html').read_text(encoding='utf8')
 rec=json.JSONDecoder().raw_decode(source.split('const records=',1)[1])[0][:2]
 for i,r in enumerate(rec):
  r.update(id='sandbox-'+str(i),label='Practice '+str(i+1),model='masked-qa',scenario=('wardrobe','screen')[i])
  r['tests']=[{},{}]
 return page(rec),rec

