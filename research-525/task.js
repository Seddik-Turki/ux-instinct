function taskAnswers(v){
 return {first:[v.firstA||null,v.firstB||null],prompted:[v.promptedA||null,v.promptedB||null],hint:!!v.hint}
}
function firstComplete(v){return !!(v.design&&v.behavior&&v.firstA&&v.firstB)}
function secondComplete(v){return !!(v.hint&&v.promptedA&&v.promptedB)}
function frozen(){return ballots.some(v=>v.hint)}
function taskUI(){
 const v=ballots[index],ready=ballots.every(firstComplete),second=ballots.every(secondComplete)
 const phase=v.hint?'prompted':'first', locked=phase==='first'?frozen():ballots.some(x=>x.seen)
 $('question').textContent=v.hint?records[index].directed:records[index].task
 $('round').textContent=v.hint?'With instructions':'On your own'
 $('startHints').hidden=!ready||!!v.hint
 $('startHints').textContent=frozen()?'Show instructions':'Lock first pass and show instructions'
 $('taskNote').textContent=second?'All pairs checked. Revealing a side locks all answers.':v.hint?'Rate each side again. Your earlier choices are locked.':ready?'Your first pass is complete. Instructions come next.':ballots.filter(firstComplete).length+' of '+ballots.length+' pairs tried. Record both sides and an interaction vote to unlock instructions.'
 $('taskAnswers').replaceChildren()
 for(const label of ['A','B']){
  const row=document.createElement('div')
  row.setAttribute('role','group')
  row.setAttribute('aria-label','Task on '+label)
  const head=document.createElement('strong');head.textContent=label;row.append(head)
  const key=phase+label
  for(const [code,caption] of [['done','Done'],['stuck','Stuck'],['skip','Skip']]){
   const b=document.createElement('button')
   b.type='button';b.textContent=caption;b.setAttribute('aria-label',label+' '+caption)
   b.setAttribute('aria-pressed',String(v[key]===code));b.disabled=locked
   b.onclick=()=>{v[key]=code;vote();$('taskAnswers').querySelector('[aria-label="'+label+' '+caption+'"]').focus()}
   row.append(b)
  }
  $('taskAnswers').append(row)
 }
 $('behavior').querySelectorAll('button').forEach(b=>b.disabled=!v.live||frozen())
 $('show').disabled=!second||!!v.seen
 $('next').textContent=ready?'Next check':'Next unrated'
 const remaining=ready?secondComplete:firstComplete
 $('next').disabled=!ballots.some((x,i)=>i!==index&&!remaining(x))
 $('next').onclick=()=>{
  for(let n=1;n<records.length;n++){
   let i=(index+n)%records.length
   if(!remaining(ballots[i])){index=i;$('trial').value=String(i);load();break}
  }
 }
}
function startHints(){
 if(!ballots.every(firstComplete))return
 ballots[index].hint=true;vote();$('question').focus()
}

const tools=document.createElement('button')
tools.id='moreTools';tools.type='button';tools.textContent='More'
tools.setAttribute('aria-expanded','false')
tools.onclick=()=>{const open=tools.parentElement.classList.toggle('more');tools.textContent=open?'Less':'More';tools.setAttribute('aria-expanded',String(open))}
$('next').after(tools)
