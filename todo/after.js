// Keep the original store, filters and row renderer. Group a bulk clear as one undo.
function enableUndo(todo) {
  const c=todo.controller, stack=[]
  const clear=c.removeCompletedItems.bind(c), remove=c.removeItem.bind(c)
  const notice=document.createElement('p')
  notice.className='info'
  notice.style.cssText='font-size:14px;margin:36px auto 0'
  notice.innerHTML='<span role="status"></span> <button type="button" style="cursor:pointer;text-decoration:underline;color:#b83f45;padding:6px">Undo</button>'
  notice.hidden=true
  document.querySelector('.todoapp').after(notice)
  const undoButton=notice.querySelector('button')
  function display() {
    const last=stack.at(-1)
    notice.hidden=!last
    notice.firstChild.textContent=last ? last.length+' task'+(last.length===1?'':'s')+' removed.' : ''
  }
  function remember(matches) {
    todo.storage.findAll(rows=>{
      const removed=rows.map((row,index)=>({row,index})).filter(e=>matches(e.row))
      if(removed.length) stack.push(removed)
      display()
    })
  }
  let clearing=false
  c.removeItem=id=>{
    if(!clearing) remember(row=>row.id===id)
    remove(id)
  }
  c.removeCompletedItems=()=>{
    remember(row=>row.completed)
    clearing=true
    try { clear() } finally { clearing=false }
  }
  function undo() {
    if(!stack.length)return
    const entries=stack.pop()
    todo.storage.restoreRows(entries)
    c._filter(true)
    display()
    const restored=document.querySelector('[data-id="'+entries[0].row.id+'"] .toggle')
    ;(restored || document.querySelector('.new-todo')).focus()
  }
  undoButton.onclick=undo
  document.addEventListener('keydown',e=>{
    if(e.defaultPrevented || e.isComposing || e.repeat || e.altKey || e.shiftKey || !stack.length) return
    if(!(e.ctrlKey || e.metaKey) || e.key.toLowerCase()!=='z') return
    if(e.target.isContentEditable || e.target.matches('textarea,input:not([type=checkbox])'))return
    e.preventDefault()
    undo()
  })
}
