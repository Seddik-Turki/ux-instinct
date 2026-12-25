for(const id of ['both','soloA','soloB']){
 const button=$(id);
 button.title='Left for A, Right for B, Home for both';
 button.addEventListener('keydown',e=>{
  if(e.defaultPrevented||e.isComposing||e.altKey||e.ctrlKey||e.metaKey||e.shiftKey)return;
  const target={ArrowLeft:'soloA',ArrowRight:'soloB',Home:'both'}[e.key];
  if(!target)return;
  e.preventDefault();
  if(e.repeat)return;
  $(target).click();
  $(target).focus({preventScroll:true});
 });
}
