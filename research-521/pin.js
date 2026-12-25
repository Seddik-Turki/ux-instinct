(() => {
 for (const e of document.querySelectorAll('textarea')) {
  let pinned=false, composing=false, h=e.clientHeight,w=e.clientWidth
  const end=()=>document.activeElement===e && !composing && e.selectionStart===e.value.length && e.selectionEnd===e.value.length
  const remember=()=>{pinned=end() && e.scrollHeight-e.scrollTop-e.clientHeight<=1}
  for(const k of ['focus','input','select','keyup','pointerup','blur'])e.addEventListener(k,remember)
  e.addEventListener('compositionstart',()=>{composing=true;pinned=false})
  e.addEventListener('compositionend',()=>{composing=false;remember()})
  e.addEventListener('scroll',()=>{if(h===e.clientHeight && w===e.clientWidth)remember()})
  new ResizeObserver(()=>{
    h=e.clientHeight;w=e.clientWidth
    if(pinned && end())e.scrollTop=e.scrollHeight
    remember()
  }).observe(e)
 }
})()
