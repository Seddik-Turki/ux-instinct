export function enhance(editor) {
  const key='ux-instinct:active-line:1'
  const initial=editor.getValue()
  try {
    const saved=JSON.parse(sessionStorage.getItem(key))
    if(saved && typeof saved.text==='string') {
      editor.setValue(saved.text)
      editor.clearHistory()
      editor.setSelections(saved.ranges)
      editor.scrollTo(saved.left,saved.top)
    }
  } catch { /* The editor remains usable with session storage disabled. */ }
  function save() {
    const text=editor.getValue()
    const {left,top}=editor.getScrollInfo()
    try {
      if(text===initial) sessionStorage.removeItem(key)
      else sessionStorage.setItem(key, JSON.stringify({text,ranges:editor.listSelections(),left,top}))
    } catch { /* Do not claim persistence. */ }
  }
  editor.on('changes',save)
  editor.on('cursorActivity',save)
  editor.on('scroll',save)
  window.addEventListener('pagehide',save)
}
