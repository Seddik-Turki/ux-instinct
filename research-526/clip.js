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
    if(x1<=x0||y1<=y0)continue
    if((croppedX&&!scrollX)||(croppedY&&!scrollY)){
      const cx=r.left+r.width/2, cy=r.top+r.height/2
      if(cx<x0||cx>=x1||cy<y0||cy>=y1)report('clipped-center',r)
      else if((croppedX&&!scrollX&&x1-x0<.8*r.width)||(croppedY&&!scrollY&&y1-y0<.8*r.height))report('clipped-edge',r)
    }
