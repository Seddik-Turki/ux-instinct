// Evaluate in the target frame after rendering. Inspect the returned candidates visually.
// Read-only. Reports positions and categories, never page text or markup.
() => {
  const flags = []
  const actions = 'button,a[href],[role=button],input,textarea,[role=checkbox],[role=slider]'
  const visible = r => r.width > 3 && r.height > 3 && r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth
  const report = (kind,r) => flags.push({kind, box:[r.left,r.top,r.width,r.height].map(Math.round)})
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
  for (const node of document.querySelectorAll(actions)) {
    const r = node.getBoundingClientRect()
    if (!visible(r) || node.closest('[inert],[aria-hidden=true]')) continue
    const css = getComputedStyle(node)
    if (css.visibility !== 'visible' || +css.opacity === 0 || css.pointerEvents === 'none') continue
    // A hidden grid parent can crop actions without causing document overflow.
    // Skip rows that scroll in the relevant direction and ordinary offscreen states.
    let x0=r.left, x1=r.right, y0=r.top, y1=r.bottom
    let croppedX=false, croppedY=false, scrollX=false, scrollY=false
    for(let a=node.parentElement;a;a=a.parentElement){
      const ac=getComputedStyle(a), b=a.getBoundingClientRect()
      if(ac.display==='contents')continue
      if(ac.overflowX!=='visible'){
        x0=Math.max(x0,b.left); x1=Math.min(x1,b.right)
        if(ac.overflowX==='auto'||ac.overflowX==='scroll')scrollX ||= a.scrollWidth>a.clientWidth+1
        else croppedX ||= b.left>r.left+3||b.right<r.right-3
      }
      if(ac.overflowY!=='visible'){
        y0=Math.max(y0,b.top); y1=Math.min(y1,b.bottom)
        if(ac.overflowY==='auto'||ac.overflowY==='scroll')scrollY ||= a.scrollHeight>a.clientHeight+1
        else croppedY ||= b.top>r.top+3||b.bottom<r.bottom-3
      }
    }
    if(document.activeElement===node && ((scrollX && x1-x0<r.width*.8)||(scrollY && y1-y0<r.height*.8)))report('focus-outside-scrollport',r)
    if(x1<=x0||y1<=y0)continue
    if((croppedX&&!scrollX)||(croppedY&&!scrollY)){
      const cx=r.left+r.width/2, cy=r.top+r.height/2
      if(cx<x0||cx>=x1||cy<y0||cy>=y1)report('clipped-center',r)
      else if((croppedX&&!scrollX&&x1-x0<.8*r.width)||(croppedY&&!scrollY&&y1-y0<.8*r.height))report('clipped-edge',r)
    }

    for (const use of node.querySelectorAll('svg use')) {
      const href = use.href.baseVal
      if (!href.startsWith('#')) continue
      const svg = use.ownerSVGElement
      const rect = svg.getBoundingClientRect()
      if (!visible(rect)) continue
      const source = node.getRootNode().getElementById(href.slice(1))
      if (!source) { report('missing-symbol',rect); continue }
      const defs = source.closest('defs')
      if (defs && getComputedStyle(defs).stroke !== 'none' && getComputedStyle(use).stroke === 'none'
          && !source.querySelector('[stroke]') && !source.hasAttribute('stroke')
          && source.querySelector('path,line,polyline,rect')) report('check-sprite-stroke',rect)
    }
    // Only flag a different interactive control actually winning the hit test.
    // Ignore fully scrolled-out rows and normal adjacent scroll boundaries.
    const x = r.x + r.width/2, y = r.y + r.height/2
    if (document.elementsFromPoint(x,y).includes(node)) {
      const top = document.elementFromPoint(x,y)?.closest(actions)
      if (top && !node.contains(top) && !top.contains(node)) report('covered-center',r)
    }
  }
  return flags
}


