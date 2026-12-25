  // An active editor can leave the viewport without losing keyboard focus.
  const active=document.activeElement
  if(active && (active.matches('textarea') || active.isContentEditable) && !active.closest('[inert],[aria-hidden=true]')){
    const r=active.getBoundingClientRect()
    const css=getComputedStyle(active)
    if(r.width>3 && r.height>4 && css.visibility==='visible' && +css.opacity>0){
      if(!visible(r))report('focused-editor-offscreen',r)
      else if(active.matches('textarea') && active.selectionStart===active.selectionEnd &&
              active.selectionEnd===active.textLength &&
              active.scrollHeight-active.scrollTop-active.clientHeight>Math.max(3,parseFloat(css.paddingBottom)||0)){
        // A deliberate scroll is legitimate. Verify the user's position before acting.
        report('inspect-draft-end',r)
      }
    }
  }
