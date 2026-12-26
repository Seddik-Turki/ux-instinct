// Evaluate on a rendered page after animations settle. No clicks or text collection.
() => {
  const failures = [];
  const targets = document.querySelectorAll('button, a[href], input, [role=checkbox], [role=button]');
  for (const [index,node] of [...targets].entries()) {
    if (node.matches(':disabled,[aria-disabled=true]') || node.closest('[inert],[aria-hidden=true]')) continue;
    const r = node.getBoundingClientRect();
    const x = r.left+r.width/2, y = r.top+r.height/2;
    if (r.width<8 || r.height<8 || x<0 || y<0 || x>=innerWidth || y>=innerHeight) continue;
    const css = getComputedStyle(node);
    if (css.visibility!=='visible' || css.pointerEvents==='none' || css.opacity==='0') continue;
    const top = document.elementFromPoint(x,y);
    if (!top || node.contains(top)) continue;
    const owner=top.closest('[role=toolbar],[role=dialog],[role=alertdialog],header,footer,[popover]');
    if(owner&&!owner.contains(node))failures.push({index,tag:node.tagName,center:[Math.round(x),Math.round(y)],coveredBy:owner.getAttribute('role')||owner.tagName});
  }
  return failures;
}
