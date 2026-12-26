const $ = selector => document.querySelector(selector)
const query = $('input'), filter = $('select'), list = $('section')
const rows = Array.from(list.querySelectorAll('details'),item=>{
  const title = item.querySelector('summary span').textContent
  const terms = [item.id,title,...Array.from(item.querySelectorAll('.copy p'),p=>p.textContent)].join(' ').toLowerCase()
  return {item,key:item.id,status:item.dataset.status,hasDemo:!!item.querySelector('a[href^="./#"]'),terms}
})
$('form').hidden = false
function update() {
  const tokens = query.value.trim().toLowerCase().split(/\s+/)
  let count = 0
  for (const {item,status,terms,hasDemo} of rows) {
    const match = filter.value==='demo' ? hasDemo : !filter.value || filter.value===status
    item.hidden = !(match && tokens.every(t=>terms.includes(t)))
    if (!item.hidden) count++
  }
  list.hidden = !count
  $('output').textContent = count ? count+(count===1?' check':' checks')+' · New and updated first' : 'No matching checks. Try a different term or reset the filters.'
}
function changed(){
  if(location.hash) history.replaceState(null,'',location.pathname)
  update()
}
query.oninput = filter.onchange = changed
$('form').onsubmit = e=>e.preventDefault()
$('form').onreset = () => {
  for(const {item} of rows)item.open=false
  requestAnimationFrame(()=>{changed();query.focus()})
}
async function follow(){
  const row = rows.find(r=>r.key===location.hash.slice(1))
  if(!row)return
  if(row.item.hidden){ query.value='';filter.value='';update() }
  row.item.open = true
  await document.fonts.ready
  await new Promise(requestAnimationFrame)
  if(location.hash !== '#'+row.key || row.item.hidden)return
  row.item.querySelector('summary').focus({preventScroll:true})
  row.item.scrollIntoView({block:'start'})
}
if (location.hash) history.scrollRestoration = 'manual'
window.addEventListener('hashchange',follow)
window.addEventListener('pageshow',follow)
update()
follow()
