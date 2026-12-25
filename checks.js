import {entries} from './catalog.js?v=8'
const $ = selector => document.querySelector(selector)
const query = $('input'), filter = $('select'), list = $('section')
const demos = {voice:'voice',chat:'chat',feed:'chat',checkout:'cart',dialog:'cart',media:'orbit',
  manipulation:'orbit',reentry:'board',editor:'board',edits:'editor',undo:'todo',navigation:'grid',search:'grid'}
const priority = {new:0,updated:1,existing:2}
entries.sort((a,b)=>priority[a[2]]-priority[b[2]] || a[1].localeCompare(b[1],'en'))
function add(el, tag, text) {
  const node = document.createElement(tag)
  node.textContent = text
  el.append(node)
  return node
}
const rows = entries.map(([key,title,status,text,extra])=>{
  const item = add(list,'details','')
  item.id = key
  const label = add(item,'summary',title)
  if (status !== 'existing') add(label,'small',status === 'new'?'New':'Updated').className = status
  const copy = add(item,'div','')
  copy.className = 'copy'
  add(copy,'p',text)
  if (extra) add(copy,'p',extra)
  const footer = add(copy,'div','')
  add(footer,'code','python scripts/route.py checks '+key)
  add(footer,'a','Link to check').href = '#'+key
  if (demos[key]) add(footer,'a','Try the demo →').href = './#'+demos[key]
  return {item, key, status, terms:[key,title,text,extra].join(' ').toLowerCase()}
})
function update() {
  const tokens = query.value.trim().toLowerCase().split(/\s+/)
  let count = 0
  for (const {item,status,terms,key} of rows) {
    const match = filter.value==='demo' ? !!demos[key] : !filter.value || filter.value===status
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
