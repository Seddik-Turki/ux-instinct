import {watch, nextTick} from './vue.js'
export function enhance(vm) {
  const form=document.querySelector('#search'), input=form.elements.query
  input.setAttribute('aria-label','Search')
  const count=document.createElement('span')
  count.setAttribute('role','status')
  form.append(count)
  form.onsubmit=e=>e.preventDefault()
  input.addEventListener('keydown',e=>{
    if(e.key==='Escape' && !e.defaultPrevented && !e.isComposing && e.keyCode!==229 && vm.searchQuery) {
      e.preventDefault()
      vm.searchQuery=''
    }
  })
  watch(()=>vm.searchQuery,async query=>{
    await nextTick()
    const n=document.querySelectorAll('tbody tr').length
    count.textContent=query?' · '+n+(n===1?' match':' matches'):''
    const url=new URL(location.href)
    if(query)url.searchParams.set('q',query)
    else url.searchParams.delete('q')
    history.replaceState(history.state,'',url)
  })
  const restore=()=>{vm.searchQuery=new URL(location.href).searchParams.get('q')||''}
  restore()
  window.addEventListener('popstate',restore)
}
