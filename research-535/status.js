  if(typeof captureTasks!=='undefined' && captureTasks && !writing && !failed && count){
   const first=ballots.filter(firstComplete).length;
   const second=ballots.filter(secondComplete).length;
   const total=ballots.length;
   const phase=first===total;
   const v=ballots[index];
   const pair='Pair '+(index+1);
   const status=done?'Votes saved':state.revision?'Unsaved changes':'Ready to submit';
   const progress=phase?'With instructions '+second+'/'+total:'First pass '+first+'/'+total;
   let next='';
   if(second===total)next=done?'All pairs complete.':'Submit to save the final answers.';
   else if(!v.design)next=pair+' needs a design vote.';
   else if(phase?secondComplete(v):firstComplete(v)){
    const target=ballots.findIndex(b=>!(phase?secondComplete(b):firstComplete(b)));
    next='Continue with pair '+(target+1)+'.';
   }else if(document.body.classList.contains('stills'))next='Choose “Try live apps” to continue pair '+(index+1)+'.';
   else if(phase&&!v.hint)next='Show instructions for this pair.';
   else{
    const missing=['A','B'].filter(side=>!v[(phase?'prompted':'first')+side]);
    next=missing.length?'Mark '+missing.join(' and ')+' as Done, Stuck or Skip.':'Choose an interaction vote.';
   }
   info.textContent=status+' · '+progress+' · '+next;
  }
