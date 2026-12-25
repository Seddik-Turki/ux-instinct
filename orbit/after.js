export function enhance(canvas,controls) {
  canvas.tabIndex=0
  canvas.setAttribute('aria-label','Orbit viewer. F for fullscreen, Home to reset.')
  canvas.addEventListener('pointerdown',()=>canvas.focus({preventScroll:true}))
  function reset(){
    // Discard remaining orbital inertia before returning to the initial pose.
    const damping=controls.enableDamping
    controls.enableDamping=false
    controls.update()
    controls.reset()
    controls.enableDamping=damping
  }
  canvas.addEventListener('dblclick',reset)
  canvas.addEventListener('keydown',async e=>{
    if(e.defaultPrevented||e.isComposing||e.keyCode===229||e.altKey||e.shiftKey||e.metaKey||e.ctrlKey||e.repeat||document.activeElement!==canvas)return
    if(e.key==='Home'){e.preventDefault();reset();return}
    if(e.key.toLowerCase()!=='f'||!document.fullscreenEnabled)return
    e.preventDefault()
    try {
      if(document.fullscreenElement===canvas)await document.exitFullscreen()
      else if(!document.fullscreenElement)await canvas.requestFullscreen()
    } catch { /* Some embedded browsers deny fullscreen. Orbit stays available. */ }
  })
  document.addEventListener('fullscreenchange',()=>canvas.focus({preventScroll:true}))
}
