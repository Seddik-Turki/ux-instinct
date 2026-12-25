from pathlib import Path
base=Path(__file__).resolve().parent
s=(base/'gallery.template.html').read_text(encoding='utf8')
s=s.replace('First impressions','Blind review').replace('2.10.5 &nbsp; / &nbsp; Generated trials','&nbsp; / &nbsp; Round 29').replace('Save votes','Export CSV').replace('ux-instinct-2105-votes','ux-instinct-round29')
s=s.replace('The three earlier control revisions are reused. ','').replace('Your votes stay in this page until you close it. Save them first.', 'Only your choices and A/B assignments are saved in this browser when local storage is available. CSV includes the key. Open it after judging.')
s=s.replace('<div id="log"></div>','<div id="log" role="status"></div><p id="saved"></p><button id="clear">Start a new ballot</button>')
s=s.replace("let index=0,", """const ballotKey='ux-instinct-29-v1';
try{
 let prev=JSON.parse(localStorage.getItem(ballotKey)||'{}');
 records.forEach((r,i)=>{let item=prev[r.id];if(item&&[0,1].includes(item.side)){sides[i]=item.side;ballots[i]=item.vote||{}}});
}catch{}
function save(){
 try{
 const state=JSON.parse(localStorage.getItem(ballotKey)||'{}');
 records.forEach((r,i)=>state[r.id]={side:sides[i],vote:ballots[i]});
 localStorage.setItem(ballotKey,JSON.stringify(state));$('saved').textContent='Ballot saved on this browser.';
 }catch{$('saved').textContent='Local saving unavailable. Export your votes before closing.'}
}
$('clear').onclick=()=>{if(confirm('Clear choices for this round and reshuffle both sides?')){try{localStorage.removeItem(ballotKey)}catch{} location.reload()}};
let index=0,""")
s=s.replace(" let v=ballots[index];"," save();let v=ballots[index];").replace("b.textContent=x;b.setAttribute","b.textContent=x;b.setAttribute('aria-label',(field==='design'?'Design ':'Interaction ')+x);b.setAttribute")
s=s.replace('function load(){','function load(){\n document.querySelector("details").open=false;')
s=s.replace('let f=document','let f=document').replace('Apps use temporary isolated storage.','')
s=s.replace('Visual preference','Design').replace('Interaction preference','Interaction').replace('Try a task after judging the design','Show task after voting on design')
s=s.replace('</style>',"""header{padding-bottom:8px}header small{letter-spacing:.09em;text-transform:uppercase} #log{font-weight:600}
#design,#behavior{gap:3px}aside b:not(:first-child){margin-left:16px}
summary{cursor:pointer;width:fit-content;text-decoration:underline;text-underline-offset:3px}details p{max-width:690px}
article,section{min-width:0}button:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid #357967;outline-offset:2px}
@media(max-width:660px){h1{font-size:24px}header small{display:none}main{padding:12px 8px}nav button,aside button,select{padding:9px 11px}aside.row{display:grid;grid-template-columns:auto 1fr;justify-content:start}aside b:not(:first-child){margin:0}nav{gap:5px}select{max-width:100%}#result{width:100%}section .row{margin-bottom:4px}}
</style>""")
s=s.replace("section:not(.active){display:none}", "section:not(.active){position:fixed;top:0;left:0;width:96vw;opacity:0;pointer-events:none;z-index:-1}") 
s=s.replace("s.classList.toggle('active',mode===labels[i])","{s.classList.toggle('active',mode===labels[i]);s.inert=mode!=='Both'&&mode!==labels[i]}")
s=s.replace('f.srcdoc=r.apps[i===sides[index]?1:0];s.append(f);', 'const src=r.apps[i===sides[index]?1:0];s.append(f);requestAnimationFrame(()=>{if(f.isConnected&&f.offsetWidth&&f.offsetHeight)f.srcdoc=src});')
(base/'review.template.html').write_text(s,encoding='utf8')


