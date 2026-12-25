import csv,json,base64,re,random,hashlib
from pathlib import Path as P
folders=dict(ledger='expense-tracker',signup='form-validator',rank='sortable-list',player='custom-video-player')
def make(app,folder):
 root=P('apps/vanilla',folder)
 read=lambda path:(root/path).read_text(encoding='utf8')
 doc=read('index.html')
 doc=re.sub(r'<script\s+src="https:.*?</script>|<link\s+href="https:.*?/>|poster=".*?"','',doc,flags=re.S)
 css=lambda m:'<style>'+re.sub('@import .*?;','',read(m[1]))+'</style>'
 doc=re.sub('<link rel="stylesheet" href="(.*?)" />',css,doc)
 doc=doc.replace('videos/gone.mp4','data:video/mp4;base64,'+base64.b64encode(P('clip.mp4').read_bytes()).decode())
 doc=doc.replace('<head>',"""<head><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; media-src data:; form-action 'none'; base-uri 'none'">""")
 before=after=''
 if app=='ledger':
  before="""Object.defineProperty(window,'localStorage',{value:{getItem:k=>k==='transactions'?JSON.stringify([{id:31,text:'Contract',amount:180},{id:32,text:'Paper',amount:-25},{id:33,text:'Taxi',amount:-10}]):null,setItem(k,v){this.getItem=x=>x===k?v:null}}});"""
 if app=='rank':
  after="""{let nodes=[...document.querySelectorAll('.draggable')];listItems.forEach((s,i)=>s.append(nodes.find(n=>n.querySelector('.person-name').textContent===richestPeople[i])));swapItems(0,1)}"""
 if app=='player':
  doc=doc.replace('</head>',"""<style>.fa-play:before{content:'▶'}.fa-stop:before{content:'■'}.fa-pause:before{content:'Ⅱ'}.controls .fa{font:20px sans-serif}#notes{width:80%;margin:24px auto;padding:10px}</style></head>""").replace('<script src="script.js">','<input id="notes" placeholder="Type notes here to test Space" aria-label="Notes"><script src="script.js">')
 return doc.replace('<script src="script.js"></script>','<script>'+before+'\n'+read('script.js')+'\n'+after+'</script>%%BUILD%%')
templates={a:make(a,f) for a,f in folders.items()}
data={}
for r in csv.DictReader(P('builds.csv').open(encoding='utf-8-sig')):
 code=P('runs',r['id']+'.js').read_bytes()
 assert hashlib.sha256(code).hexdigest()==r['code']
 k='|'.join(r[z] for z in ['app','model','host','rep'])
 data.setdefault(k,[]).append(dict(id=r['id'],arm=r['arm'],code=code.decode()))
rng=random.Random(101)
for v in data.values():rng.shuffle(v)
def embed(x):return json.dumps(x).replace('<',r'\u003c')
P('Try.html').write_text(P('demo.html').read_text(encoding='utf-8-sig').replace('BUILDS_HERE',embed(data)).replace('TEMPLATES_HERE',embed(templates)),encoding='utf8')

