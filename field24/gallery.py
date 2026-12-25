from deck import mapping,safe,P
import random,base64
rows=list(mapping().items())
rng=random.Random(2407)
rng.shuffle(rows)
imgs={x['id']:'data:image/jpeg;base64,'+base64.b64encode(P('first-look',x['id']+'.jpg').read_bytes()).decode() for _,pair in rows for x in pair}
P('First-look.html').write_text("""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>First impressions · UX Instinct</title>
<style>
body{background:#19191c;color:#f5f4ef;font:16px system-ui;margin:3vw}header,footer,nav{display:flex;align-items:center;gap:10px;flex-wrap:wrap}header{justify-content:space-between}h1{font-size:clamp(21px,2vw,32px);font-weight:550}button{background:#303036;color:inherit;border:1px solid #525259;border-radius:9px;padding:10px 16px;cursor:pointer;font:inherit}button:hover,button.active{background:#c1eed9;color:#142921}main{display:grid;grid-template-columns:1fr 1fr;gap:1.4vw;margin:18px 0}main button{padding:0;overflow:hidden}img{width:100%;display:block}main span{display:block;padding:8px}footer{justify-content:center}dialog{padding:0;border:none;max-width:98vw}dialog::backdrop{background:#000d}dialog img{width:min(1280px,97vw);cursor:zoom-out}p{color:#c6c6cf}pre{white-space:pre-wrap;font:inherit;line-height:1.6}</style>
<header><h1>Which would you try first?</h1><nav><button id=prev>←</button><span id=count></span><button id=next>→</button></nav></header>
<p>Judge the first screen alone. Click either preview to enlarge it. Votes save here separately from the interactive test.</p>
<main><button><img alt="Preview A"><span>A · Enlarge</span></button><button><img alt="Preview B"><span>B · Enlarge</span></button></main>
<footer id=choices><button>A</button><button>Tie</button><button>Neither</button><button>B</button></footer>
<hr style="margin:32px 0;border:1px solid #343439"><nav><button id=results>Reveal totals</button><button id=download>Export votes with answers</button><span id=statusmsg></span></nav><pre id=report hidden></pre>
<dialog><img alt="Click to close"></dialog>
<script>const rows="""+safe(rows)+",imgs="+safe(imgs)+r"""
const $=s=>document.querySelector(s), key='ux24.look1',votes=JSON.parse(localStorage.getItem(key)||'{}')
let i=Math.max(0,rows.findIndex(([k])=>!votes[k]))
function draw(){
 const [k,p]=rows[i]
 $('#count').textContent=(i+1)+' / '+rows.length
 $('#statusmsg').textContent=Object.keys(votes).length+' voted'
 document.querySelectorAll('main img').forEach((el,n)=>{
 el.src=imgs[p[n].id];el.parentElement.onclick=()=>{$('dialog img').src=el.src;$('dialog').showModal()}})
 document.querySelectorAll('footer button').forEach(b=>{
 b.classList.toggle('active',votes[k]===b.textContent)
 b.onclick=()=>{votes[k]=b.textContent;localStorage.setItem(key,JSON.stringify(votes))
 for(let n=1;n<rows.length;n++){let j=(i+n)%rows.length;if(!votes[rows[j][0]]){i=j;break}}
 draw()}})
 let totals=[{},{}],csv=['app,model,run,A,B,vote,winner,group']
 for(const [id,pair] of rows){
 const [,app,m,r]=id.split('|'),ctrl=+(app==='Allot'||app==='Portion'),v=votes[id]
 if(!v)continue
 const w=['A','B'].includes(v)?(ctrl?v:pair[+(v==='B')].arm):v
 totals[ctrl][w]=(totals[ctrl][w]||0)+1
 csv.push([app,m,r,...pair.map(x=>x.id),v,w,ctrl?'identical prompts':'active'].join(','))}
 $('#report').textContent=totals.map((t,n)=>(n?'Identical prompts (12)   ':'Guidance tested (36)   ')+(n?['A','B']:['skill','alone']).concat(['Tie','Neither']).map(a=>a+' '+(t[a]||0)).join('   ·   ')).join('\n')
 $('#download').onclick=()=>{let a=document.createElement('a');a.download='first-look-votes.csv';a.href='data:text/csv;charset=utf-8,'+encodeURIComponent(csv.join('\r\n'));a.click()}
}
$('dialog').onclick=()=>$('dialog').close()
$('#prev').onclick=()=>{i=(i+rows.length-1)%rows.length;draw()}
$('#next').onclick=()=>{i=(i+1)%rows.length;draw()}
$('#results').onclick=()=>{$('#report').hidden=!$('#report').hidden;$('#results').textContent=$('#report').hidden?'Reveal totals':'Hide totals'}
draw()</script>""",encoding='utf8')
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel="msedge")
 p=b.new_page()
 p.goto(P('First-look.html').resolve().as_uri())
 p.locator('main button').first.click()
 p.locator('dialog img').click()
 for n in range(48):
  p.wait_for_function("Array.from(document.querySelectorAll('main img')).every(x=>x.complete&&x.naturalWidth===1280)")
  p.locator('footer button').first.click()
 p.reload()
 p.click('#results')
 print(p.inner_text('#report'))
 with p.expect_download() as d:p.click('#download')
 assert len(d.value.path().read_text().splitlines())==49
 b.close()
