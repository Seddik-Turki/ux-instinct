(()=>{
 let tick=0;
 const keys=['picked','right','up'], buttons=[...$('keySteps').children],selected=b=>b.getAttribute('aria-pressed')==='true';
 const clamp=(v,max)=>Math.min(max,Math.max(0,v));
 const report=(v,pos,neg)=>v?Math.abs(v)+' px '+(v>0?pos:neg):'';
 function draw(){
  buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===tick)));
  const wall=$('motion').querySelector('.mo-cards');
  wall.replaceChildren();
  for(let j=0;j<2;j++){
   const run=records[index].runs[Number(j===sides[index])][$('dragDir').value];
   const step=run[keys[tick]],base=run.picked.pt,prior=run[keys[Math.max(0,tick-1)]].pt;
   const fig=document.createElement('figure');
   fig.innerHTML='<div class="crop"><div class="film"><img><svg viewBox="0 0 1280 860" aria-hidden="true"></svg></div></div><figcaption></figcaption>';
   const img=fig.querySelector('img'),film=fig.querySelector('.film'),line=fig.querySelector('svg');
   img.alt='Version '+labels[j]+' · '+buttons[tick].textContent;
   img.src='data:image/jpeg;base64,'+step.img;
   if(base&&selected($('zoomMotion'))){
    const x=clamp(base[0]/1280*300-50,200),y=clamp(base[1]/860*300-50,200);
    film.style.transform='translate(-'+x+'%,-'+y+'%) scale(3)';
   }
   const c=tick&&run[keys[tick]+'Check'];
   let message=run.turned?'Iris selected':'Orbit uncertain';
   if(tick){
    message=!c.track?'Position uncertain':!c.moved?'Iris did not move on its own':[report(c.dx,'right','left'),report(c.dy,'down','up')].filter(Boolean).join(' · ')||'No visible movement';
   }
   if(prior&&step.pt&&selected($('pathMotion'))&&(!tick||c.track)){
    const [x,y]=prior,[u,v]=step.pt;
    const mark=(w,color)=>'<g fill="none" stroke="'+color+'" stroke-width="'+w+'"><circle cx="'+x+'" cy="'+y+'" r="6"/><path d="M'+x+' '+y+'L'+u+' '+v+'"/></g>';
    line.innerHTML=mark(6,'white')+mark(3,'#8e1a3f')+(tick?'<circle fill="#8e1a3f" stroke="white" stroke-width="2" cx="'+u+'" cy="'+v+'" r="4"/>':'');
   }
   fig.querySelector('figcaption').textContent='Version '+labels[j]+' · '+message;
   wall.append(fig)
  }
  $('moHelp').textContent=['Starting positions after orbit and selection.','Right was pressed five times. Compare horizontal travel.','Up was pressed five times. Compare vertical travel.'][tick];
 }
 $('motionOpen').onclick=()=>{tick=0;draw();$('motion').showModal();buttons[0].focus()};
 $('exitMotion').onclick=()=>$('motion').close();
 $('dragDir').onchange=draw;
 for(const el of [$('zoomMotion'),$('pathMotion')])el.onclick=()=>{el.setAttribute('aria-pressed',String(!selected(el)));draw()};
 buttons.forEach((b,i)=>{
  b.onclick=()=>{tick=i;draw()};
  b.onkeydown=e=>{
   if(e.shiftKey||e.altKey||e.metaKey||e.ctrlKey||e.isComposing||!['ArrowLeft','ArrowRight'].includes(e.key))return;
   e.preventDefault();
   tick=clamp(tick+(e.key==='ArrowRight'?1:-1),2);buttons[tick].focus();draw()
  }
 })
})();
