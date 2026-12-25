;(()=>{
 const by=id=>document.getElementById(id), backup=by('export');
 const css=document.createElement('style');
 css.textContent='#submitVote{font-weight:600;background:#155a48;color:#fff;border-color:#155a48;padding:10px 20px;min-width:130px}#submitVote:disabled{opacity:1;background:#dee5e0;border-color:#d2dcd6;color:#445d51;cursor:default}#submitInfo{font-size:13px;color:#39554c;max-width:340px}#submitInfo.error{color:#9f361d}#voteBar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-left:auto}#hubLink{font-size:14px;color:#155a48}#export{font-size:13px;margin-left:10px}#saved{display:none}@media(max-width:900px){#voteBar{grid-column:1/-1;width:100%;justify-content:space-between;margin-top:6px}#submitInfo{flex:1;min-width:125px}}';
 document.head.append(css);
 const bar=document.createElement('div');
 bar.id='voteBar';
 bar.innerHTML='<span id="submitInfo" role="status" aria-live="polite"></span><button type="button" id="submitVote">Submit votes</button>';
 document.querySelector('aside').append(bar);
 const link=document.createElement('a');
 link.id='hubLink';link.href='/';link.textContent='All reviews';
 backup.replaceWith(link);
 by('clear').after(backup);
 backup.textContent='Export CSV backup';
 const button=by('submitVote'),info=by('submitInfo');
 const digest='__DIGEST__',key=ballotKey+':submit:'+location.pathname+':'+digest;
 let state,writing=false,notice='',failed=false;
 try{state=JSON.parse(localStorage.getItem(key))}catch{}
 if(!state)state={ballot:crypto.randomUUID().replaceAll('-',''),revision:0,last:''};
 const persist=()=>{try{localStorage.setItem(key,JSON.stringify(state))}catch{}};
 persist();
 const rows=()=>ballots.map((v,i)=>({side:sides[i]?'B':'A',design:v.design||null,behavior:v.behavior||null,designSeen:!!v.designSeen,behaviorSeen:!!v.behaviorSeen,seen:!!v.seen}));
 const signature=list=>JSON.stringify(list.map(({seen,...r})=>r));
 function refresh(){
  const data=rows(),count=data.filter(r=>r.design||r.behavior).length,done=signature(data)===state.last;
  button.disabled=writing||!count||done;
  button.textContent=writing?'Submitting…':done?'Submitted ✓':failed?'Retry submit':state.revision?'Update votes':'Submit votes';
  info.classList.toggle('error',failed);
  const progress=count+' of '+data.length+' pairs';
  info.textContent=writing?'Saving to this computer…':failed?notice:done?'Saved to workspace · '+progress:!count?'Choose A, B or Tie to submit.':(state.revision?'Unsaved changes':'Ready to submit')+' · '+progress;
 }
 async function submitVotes(){
  if(button.disabled)return;
  const data=rows();
  writing=true;failed=false;refresh();
  const timer=new AbortController(),timeout=setTimeout(()=>timer.abort(),9000);
  try{
   const response=await fetch('/submit'+location.pathname,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ballot:state.ballot,revision:state.revision,digest,rows:data}),signal:timer.signal});
   if(response.status===409){failed=true;notice='Another tab saved changes. Reload before submitting.';return}
   if(!response.ok)throw Error();
   const result=await response.json();
   if(!result.submitted||!result.revision)throw Error();
   state.last=signature(data);state.revision=result.revision;persist();
  }catch{
   failed=true;notice='Not confirmed. Open Start reviews.cmd and retry here.';
  }finally{clearTimeout(timeout);writing=false;refresh()}
 }
 button.onclick=submitVotes;
 const originalVote=vote;
 vote=function(){originalVote();refresh()};
 by('clear').onclick=()=>{
  if(writing||!confirm('Start a new ballot? Previous submissions will stay saved. Unsubmitted changes will be lost.'))return;
  try{localStorage.removeItem(ballotKey);localStorage.removeItem(key)}catch{}
  location.reload()
 };
 window.addEventListener('keydown',e=>{
  if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)&&!e.isComposing&&!e.repeat){e.preventDefault();submitVotes()}
 });
 button.title='Submit all rated pairs · Ctrl+Enter';
 refresh();
})();


