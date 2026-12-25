// Evaluate in the target frame after rendering. Inspect the returned candidates visually.
// Read-only. Reports positions and categories, never page text or markup.
() => {
  const flags = []
  const actions = 'button,a[href],[role=button],input,textarea,[role=checkbox],[role=slider]'
  const visible = r => r.width > 3 && r.height > 3 && r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth
  const report = (kind,r) => flags.push({kind, box:[r.left,r.top,r.width,r.height].map(Math.round)})
  for (const node of document.querySelectorAll(actions)) {
    const r = node.getBoundingClientRect()
    if (!visible(r) || node.closest('[inert],[aria-hidden=true]')) continue
    const css = getComputedStyle(node)
    if (css.visibility !== 'visible' || +css.opacity === 0 || css.pointerEvents === 'none') continue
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
