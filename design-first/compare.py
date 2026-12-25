from review import *
import random
cases=[]
rng=random.Random(4309)
sides=[0,1,1,0]
rng.shuffle(sides)
for i,f in enumerate(sorted(out.glob('*-before.html'))):
 key=f.stem[:-7]
 end=out/(key+'.html')
 if not end.exists():continue
 meta=json.loads((out/(key+'.json')).read_text(encoding='utf8'))
 panels=[load(f,True),load(end,True)]
 if sides[i]:panels.reverse()
 cases.append(dict(key=key,name=('Flux' if key.startswith('glass') else 'Nightshift FM')+' / '+meta['model'],task=meta['task'],pages=panels,after=1-sides[i]))
assert len(cases)==4
P('Compare.html').write_text("""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>UX Instinct / Design first</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#e9ece9;color:#162d29;font:14px system-ui}header,nav,footer,section>div{display:flex;gap:10px;align-items:center;flex-wrap:wrap}header,footer{padding:12px 18px;justify-content:space-between}b{letter-spacing:-.5px;font-size:18px}small{font-size:12px}button,select{font:inherit;color:inherit;background:#fff;border:1px solid #ced6d2;border-radius:7px;padding:7px 12px;cursor:pointer}button:hover,[aria-pressed=true]{color:white;background:#18594f}main{display:flex;gap:10px;padding:0 14px}section{min-width:0;flex:1}section>div{justify-content:space-between;margin:0 0 8px}article{background:white;overflow:hidden;border-radius:8px;height:calc(100dvh - 187px);min-height:400px}iframe{border:0;display:block;transform-origin:top left}p{margin:0 16px 12px}strong{padding-left:6px}
@media(max-width:720px){main{display:block}article{height:55vh;min-height:250px}section{margin-bottom:12px}}
</style>
<header><b>UX Instinct &nbsp; / &nbsp; Design first</b><nav><select id=app aria-label=App></select><select id=size aria-label=Viewport><option value=1280>Desktop</option><option value=390>Phone</option><option value=0>Fit panel</option></select><button id=reset>Restart pair</button><button id=reveal>Reveal versions</button></nav></header>
<main></main>
<footer><nav id=votes>Which would you keep? <button>A</button><button>Tie</button><button>B</button></nav><nav><span id=count></span><button id=download>Export votes</button></nav></footer>
<p>One draft, two stages. Expand either side for a closer look. Restart resets both apps. Votes stay in this browser where supported.</p>
<script>
const cases="""+json.dumps(cases).replace('<',r'\u003c')+r"""
const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)], key='ux25staged'
let votes={},show=false,big=-1
try{votes=JSON.parse(localStorage.getItem(key)||'{}')}catch{}
cases.forEach((c,i)=>$('#app').add(new Option(c.name,i)))
const current=()=>cases[+$('#app').value]
for(let i=0;i<2;i++){
 const s=document.createElement('section')
 s.innerHTML='<div><strong></strong><button>Expand</button></div><article><iframe sandbox="allow-scripts allow-forms allow-modals" allow="fullscreen" title="Version '+('AB'[i])+'"></iframe></article>'
 $('main').append(s)
 s.querySelector('button').onclick=()=>{big=big===i?-1:i;update()}
}
function fit(){all('article').forEach(a=>{
 if(!a.clientWidth)return
 const width=+$('#size').value||a.clientWidth,scale=Math.min(a.clientWidth/width,1)
 Object.assign(a.firstChild.style,{width:width+'px',height:a.clientHeight/scale+'px',transform:'scale('+scale+')',marginLeft:Math.max(0,(a.clientWidth-width)/2)+'px'})
})}
function update(){
 all('section').forEach((s,i)=>{
 s.hidden=big!==-1&&big!==i
 s.querySelector('button').textContent=big===i?'Compare both':'Expand '+('AB'[i])
 s.querySelector('strong').textContent='AB'[i]+(show?(current().after===i?'   /   Interaction pass':'   /   Initial draft'):'')
 })
 $('#reveal').textContent=show?'Hide versions':'Reveal versions'
 all('#votes button').forEach(b=>b.setAttribute('aria-pressed',votes[current().key]===b.textContent))
 $('#count').textContent=Object.keys(votes).length+' of 4 judged'
 fit()
}
function read(){big=-1;show=false;update();all('iframe').forEach((f,i)=>f.srcdoc=current().pages[i])}
$('#app').onchange=$('#reset').onclick=read
$('#size').onchange=window.onresize=fit
$('#reveal').onclick=()=>{show=!show;update()}
all('#votes button').forEach(b=>b.onclick=()=>{votes[current().key]=b.textContent;try{localStorage.setItem(key,JSON.stringify(votes))}catch{}update()})
$('#download').onclick=()=>{
 const rows=['case,vote,winner']
 for(const c of cases){const v=votes[c.key];if(v)rows.push([c.key,v,v==='Tie'?'tie':v==='AB'[c.after]?'after':'draft'].join(','))}
 const a=document.createElement('a');a.href='data:text/csv;charset=utf-8,'+encodeURIComponent(rows.join('\r\n'));a.download='design-first-votes.csv';a.click()
}
read()
</script></html>""",encoding='utf8')

