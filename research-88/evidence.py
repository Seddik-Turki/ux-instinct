from study import *
import csv,base64
rows=[]
data=[]
for k,m,a in [(k,m,a) for k,m,_ in plan for a in ['control','inline','revised']]:
 name=f'{k}-{m.split("-")[-1]}-{a}'
 f=(out if a=='revised' else Path('../research-87/outputs'))/(name+'.result')
 if not all((out/(k+'-'+m.split('-')[-1]+'-'+arm+'.result')).exists() for arm in ['revised']):continue
 r=read(f)
 meta=read(f.with_suffix('.json'))
 assert meta['output']==sha(f.with_suffix('.html').read_bytes())
 assert meta['prompt']==read(root/'freeze.json')['prompts'][k]
 assert not r.get('issue'),(name,r)
 row=dict(typingSafe=read(out/(name+'.typing'))['typingSafe'],clean=not bool(r['errors']),app=name,model=m,arm=a,run=k[-1],input=meta['usage'][0]['input_tokens'],output=meta['usage'][0]['output_tokens'],keyboard=bool(r.get('undo') and r.get('redo')),buttons=bool(r.get('buttonUndo') and r.get('buttonRedo')),**{key:r.get(key) for key in ['drag','undo','redo','escape','branch','camera','bounded','touch','secondSafe','releaseSafe','touchCancel']})
 rows.append(row)
 data.append(dict(**row,mobile=base64.b64encode(f.with_suffix('.mobile.jpg').read_bytes()).decode(),values=r,img=base64.b64encode(f.with_suffix('.jpg').read_bytes()).decode()))
with open('checks.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]))
 w.writeheader()
 w.writerows(rows)
for a in ['control','inline','revised']:
 subset=[r for r in rows if r['arm']==a]
 print(a,sum(r['input'] for r in subset),{k:(sum(r[k]==True for r in subset),sum(r[k]!=None for r in subset)) for k in ['typingSafe','clean']+list(rows[0])[8:]})
s="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Rackhouse · Interaction results</title>
<style>body{font:16px/1.5 system-ui;background:#f8f6ee;color:#262b28;margin:auto;padding:4vw;max-width:1640px}h1{font-size:clamp(31px,5vw,66px);line-height:1.1;letter-spacing:-.05em;margin:.3em 0}p{max-width:72ch}select{font:inherit;background:white;padding:10px;border:1px solid;border-radius:6px}main{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}article{background:white;border:1px solid #ccc;border-radius:10px;padding:14px;margin-top:20px}img{width:100%;display:block;max-height:620px;object-fit:contain;cursor:zoom-in}img.full{position:fixed;inset:0;background:#181d1d;max-height:none;height:100vh;z-index:3;cursor:zoom-out}h2{margin:0 0 10px}table{width:100%;border-collapse:collapse;font-size:14px}td,th{text-align:left;padding:6px;border-bottom:1px solid #ddd}td:last-child{text-align:right;font-weight:600}.yes{color:#00614a}.no{color:#ab361d}small{letter-spacing:.08em} @media(max-width:975px){main{grid-template-columns:1fr}}</style>
<small>UX INSTINCT &nbsp; / &nbsp; STUDY 88</small><h1>Rackhouse</h1><p>Click any screenshot to enlarge it. Compare the original screens and measured shelf heights. Each test starts fresh. A dash means the required earlier step was unavailable. Both keyboard and button tests require a working undo and redo pair.</p>
<label>Generation <select id=pick></select></label> <label>Layout <select id=layout><option value=img>Desktop</option><option value=mobile>Phone</option></select></label><main></main>
<p>Camera checks compare Front and Corner canvas images and check that all three readings survive both presets and Reset. An extra test temporarily inserts a text field after a shelf move. Ctrl+Z must erase the typed word and Ctrl+Shift+Z restore it, without changing any shelf. The touch test holds one finger on the middle shelf, moves another on the top shelf, releases a separate mouse drag, then cancels the touches. A safe second input keeps the first preview or restores the original heights.</p>
<script>
const rows=DATA,pick=document.querySelector('select'),main=document.querySelector('main');
const checks={typingSafe:'Text field keeps native undo',clean:'No runtime errors',drag:'Move only middle shelf',bounded:'Stay between neighbors',camera:'Camera preserves heights',keyboard:'Ctrl+Z and Ctrl+Shift+Z',buttons:'Undo and Redo buttons',escape:'Escape restores heights',branch:'Redo after Escape',touch:'Touch preview',secondSafe:'Second finger safe',releaseSafe:'Other pointer release safe',touchCancel:'Touch cancellation restores heights'};
const steps={initial:'Start',moved:'After drag',afterUndo:'After Ctrl+Z',preview:'Preview before Escape',escaped:'After Escape and release',touch1:'First finger',touch2:'Second finger',foreignRelease:'Mouse release',cancelled:'Touch cancellation'};
const label=r=>r.model+' / run '+r.run;
for(const s of new Set(rows.map(label)))pick.add(new Option(s,s));
function show(){main.innerHTML='';for(const r of rows.filter(r=>label(r)==pick.value).sort((a,b)=>a.arm.localeCompare(b.arm))){
let article=document.createElement('article');article.innerHTML='<h2>'+(r.arm=='control'?'Plain':r.arm=='inline'?'Original reminder':'Revised reminder')+'</h2><img alt="Initial configurator" src="data:image/jpeg;base64,'+r[document.querySelector('#layout').value]+'"><table>'+Object.entries(checks).map(([k,v])=>'<tr><td>'+v+'</td><td class="'+(r[k]==null?'':r[k]?'yes':'no')+'">'+(r[k]==null?'—':r[k]?'Pass':'Fail')+'</td></tr>').join('')+'</table><h3>Displayed heights</h3><table>'+Object.entries(steps).map(([k,v])=>'<tr><td>'+v+'</td><td>'+(r.values[k]||[]).join(' · ')+'</td></tr>').join('')+'</table>';const photo=article.querySelector('img');photo.tabIndex=0;photo.onclick=()=>photo.classList.toggle('full');photo.onkeydown=e=>{if(e.key=='Enter')photo.click()};main.append(article)}}
document.addEventListener('keydown',e=>{if(e.key=='Escape')document.querySelector('img.full')?.click()});pick.onchange=document.querySelector('#layout').onchange=show;show()</script></html>"""
Path('Results.html').write_text(s.replace('=DATA,','='+json.dumps(data)+','),encoding='utf8')


