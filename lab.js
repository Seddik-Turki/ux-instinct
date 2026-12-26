import {cases} from './cases.js?v=8'
const $=s=>document.querySelector(s)
const delay=ms=>new Promise(r=>setTimeout(r,ms))
const stage=$('.stage'), run=$('#run'), status=$('#feedback')
let active, version=0
const frames=()=>Array.from(stage.querySelectorAll('iframe'))
const windows=()=>frames().map(f=>f.contentWindow)
async function loaded(current){
 for(let n=0;n<600;n++){
  if(current!==version)return
  if(windows().every(w=>cases[active].ready(w)&&w.document.readyState==='complete'))return
  await delay(100)
 }
 throw new Error(active==='orbit'?'WebGL 2 is unavailable. Enable hardware acceleration or try a different browser.':'Loading took too long. Reset the example to try again.')
}
async function reload(current){
 await delay(850)
 if(current!==version)return
 const wait=frames().map(f=>new Promise((resolve,reject)=>{
  const t=setTimeout(()=>reject(new Error('Reload timed out. Use Reset.')),60000)
  f.addEventListener('load',()=>{clearTimeout(t);resolve()},{once:true})
 }))
 windows().forEach(w=>w.location.reload())
 await Promise.all(wait)
 await loaded(current)
}
function panel(mode,heading,subtitle){
 const el=$('#panel').content.firstElementChild.cloneNode(true), f=el.querySelector('iframe')
 const url=active+'/?mode='+mode
 el.querySelector('b').textContent=heading
 el.querySelector('small').textContent=subtitle
 const full=el.querySelector('.full'), out=el.querySelector('.out')
 out.href=url
 full.setAttribute('aria-label','Fullscreen '+heading)
 out.setAttribute('aria-label','Open '+heading+' in a new tab')
 full.onclick=async()=>{
  try{await f.requestFullscreen()}catch{status.textContent='Fullscreen unavailable. Use the arrow beside it to open a separate page.'}
 }
 f.src=url
 f.title=heading+' — '+cases[active].title
 stage.append(el)
}
async function show(){
 const current=++version
 active=Object.hasOwn(cases,location.hash.slice(1))?location.hash.slice(1):'todo'
 const c=cases[active]
 document.querySelectorAll('nav a').forEach(a=>{
  if(a.hash==='#'+active)a.setAttribute('aria-current','page')
  else a.removeAttribute('aria-current')
 })
 $('#task').textContent=c.title
 $('#tip').textContent=c.hint
 run.textContent=c.run;run.disabled=true
 status.textContent='Loading both versions…'
 const topics={board:['reentry','editor'],cart:['checkout','dialog'],chat:['chat','feed'],todo:['undo'],grid:['search','navigation'],editor:['reentry','edits'],orbit:['media','manipulation'],voice:['voice','chat']}
 $('#checks').replaceChildren('Related skill checks ')
 for (const key of topics[active]){
  const link=document.createElement('a')
  link.href='checks.html#'+key
  link.textContent=key
  $('#checks').append(link,'  ')
 }
 $('#source').innerHTML='<a href="https://github.com/'+c.repo+'" target="_blank" rel="noopener">'+(active==='voice'?'Notebook source':'Original source')+' ↗</a>'
 $('#detail').innerHTML='<p>'+c.detail+' <a href="'+active+'/'+(c.patch||'after.js')+'">Read the change ↗</a></p><p>'+c.fact+' <a href="'+c.ref+'">'+c.label+' ↗</a></p>'
 stage.replaceChildren()
 stage.dataset.example=active
 panel('before','Before',active==='voice'?'Unguarded demo':'Original behavior')
 panel('after','After','With UX Instinct')
 try{
  await loaded(current)
  if(current===version){status.textContent=c.initial;run.disabled=false}
 }catch(err){if(current===version)status.textContent=err.message}
}
run.onclick=async()=>{
 const current=version
 run.disabled=true;status.textContent='Running both examples…'
 try{
  const result=await cases[active].play(windows(),()=>reload(current))
  if(current===version)status.textContent=result
 }catch(err){if(current===version)status.textContent='Reset both examples to try again.'}
 finally{if(current===version)run.disabled=false}
}
$('#reset').onclick=()=>{
 if(['editor','board','cart'].includes(active)){
  frames().forEach(f=>f.remove())
  try{sessionStorage.removeItem('ux-instinct:'+(active==='editor'?'active-line':active)+':1')}catch{}
 }
 show()
}
$('#notes').onclick=e=>{e.preventDefault();$('#evidence').open=true;$('#evidence').scrollIntoView()}
window.addEventListener('hashchange',()=>{if(Object.hasOwn(cases,location.hash.slice(1))||!location.hash)show()})
show()

let noticeTimer
async function copyText(value,message){
 try{
  await navigator.clipboard.writeText(value)
  clearTimeout(noticeTimer)
  $('#copied').textContent=message
  noticeTimer=setTimeout(()=>$('#copied').textContent='',2400)
 }catch{
  $('#selection').value=value
  $('#manual').showModal()
  $('#selection').select()
 }
}
$('#share').onclick=()=>copyText(new URL('#'+active,location.origin+location.pathname).href,'Example link copied')
$('#copy').onclick=()=>copyText($('.cmd code').textContent,'Install command copied')
