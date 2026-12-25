"""Render a portable offline report. Embedded data excludes generated source."""
import csv,json,pathlib
from pathlib import Path
root=Path(__file__).resolve().parent
rows=list(csv.DictReader((root/'scores.csv').open(encoding='utf8')))
assert len(rows)==106
html="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>UX Instinct · Automatic activation</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f6f5ee;color:#183d36;font:17px/1.55 'Segoe UI',system-ui,sans-serif}main,header,footer{width:min(1080px,91%);margin:auto}header{border-top:5px solid;padding:22px 0;display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}small,header,dt{font:600 13px/1.4 Consolas,monospace;letter-spacing:1px;text-transform:uppercase}h1,h2{font:normal clamp(42px,6vw,74px)/1.03 Georgia;letter-spacing:-.04em;margin:24px 0}h1{max-width:18ch}h2{font-size:clamp(29px,4vw,42px);margin-top:55px}p{max-width:78ch}a{color:#006655;text-underline-offset:4px}section{margin:26px 0}select{max-width:100%;padding:8px 30px 8px 12px;font:inherit;color:inherit;background:white;border:1px solid #9cafa1;border-radius:4px}label{display:inline-block;margin-right:20px;margin-bottom:8px}label span{display:block;font-size:15px;font-weight:600;margin-bottom:5px}aside{background:#103f39;color:white;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin:18px 0;padding:26px;gap:20px}aside strong{display:block;font:normal clamp(36px,5vw,56px) Georgia;color:#ffdf9d}aside em{display:block;font-style:normal}aside p{grid-column:1/-1;margin:0;color:#deeee8;border-top:1px solid #43756d;padding-top:16px}.scroll{overflow:auto}table{width:100%;border-collapse:collapse;font-size:16px;text-align:left}th,td{padding:11px 14px;border-bottom:1px solid #c8d3c8}th{font-weight:600;background:#e1e8dd}td:first-child{font-weight:600}.dots{white-space:nowrap}.dots i{display:inline-block;background:#d5ddd8;width:16px;height:16px;margin:0 2px;border-radius:3px}.dots i.y{background:#137569}.dots i.n{background:#b35126}.dots b{margin-left:10px}summary{font-weight:600;cursor:pointer;padding:8px 0}details{margin:24px 0}footer{margin:56px auto;padding:18px 0;border-top:2px solid}a{margin-right:14px}.caption{font-size:15px;color:#415f56}.key{color:#95401b}td.gain{color:#006b56;font-weight:bold}tr.focus{background:#fff1d2}
@media(max-width:660px){aside{grid-template-columns:1fr 1fr;padding:18px;gap:13px}aside div:nth-child(3){grid-column:1/-1}label{display:block;margin-right:0}select{width:100%}.dots i{width:12px;height:12px}td,th{padding:8px}body{font-size:16px}}
</style><header><span>UX Instinct / Experiment 02</span><span>16 Dec 2026 · Codex</span></header><main>
<h1>Can the prompt leave the skill out?</h1>
<p>We ran 106 fresh builds without naming UX Instinct. The project setup puts the interaction guidance in a marked section of AGENTS.md. Codex can use it without fetching the skill file. The standalone installations depend on the agent choosing to open the skill.</p>
<h2>Dashboard comparison</h2>
<label><span>Compare project guidance with</span><select id="baseline"></select></label>
<label><span>Scoring method</span><select id="metric"><option value="passed">Frozen checks</option><option value="revised">Allow alternate error messages</option></select></label>
<aside id="summary" aria-live="polite"></aside>
<p class="caption">Each condition has five dashboards. A behavior earns one point only when both observations pass. Replay allows helpful save errors outside the original status field. Hosts are UI UX Pro Max and UX Flow excerpts.</p>
<div class="scroll" id="cases"></div>
<p class="caption">One square per build. Green means pass. <span class="key">Rust means the pair did not pass</span>, including when a confirmation prevented further navigation. Flags are separate observations.</p>
<details open><summary>All dashboard setups</summary><div id="all" class="scroll"></div></details>
<h2>The fullscreen test</h2>
<p>F should toggle fullscreen only in the focused viewer. The editor already uses F to frame the selected object. Typing in search should work in both. The table counts builds passing the binding and focus test, separately from the other checks.</p>
<div class="scroll" id="media"></div><p id="static"></p>
<h2>Was the skill actually invoked?</h2><p id="trace"></p>
<p>In separate no-tool checks, Codex identified the old and new skill names in the catalog. It also recovered a random label supplied only through the project instructions. That shows the instructions reached this session. It cannot prove which lines influenced an individual build.</p>
<p id="cost"></p>
<h2>What the experiment leaves open</h2>
<p>These are short, controlled implementation tasks in Chrome using one model and shared screen shells. A passing score measures a chosen convention. It does not measure user preference. The viewer repeat and shortcut checks overlap. The dashboard assumes filtering clears hidden selections. A product that deliberately retains them needs different checks.</p>
</main><footer><a href="RESULTS.md">Full results</a><a href="scores.csv">Per-build CSV</a><a href="README.md">Method and installation</a></footer>
<script>
const data=ROWS, el=id=>document.getElementById(id);
const names={hosts:"Hosts alone",original:"Hosts + original skill",discovery:"Hosts + renamed skill",auto:"Hosts + project guidance",generic:"Hosts + brief checklist",matched:"Hosts + detailed checklist",bare:"No supplied guidance",solo:"Project guidance alone",pro:"UI UX Pro Max",flow:"UX Flow"};
const testNames={history:"Back and Forward",reload:"Restore filters and page",focus:"Focus after navigation","page selection":"Select a page","selection boundary":"Change filter safely",draft:"Restore a draft",repeat:"Avoid duplicate writes",recovery:"Retry a rejected save","late save":"Save while switching records"};
const sum=(rs,k)=>rs.reduce((s,r)=>s+Number(r[k]),0), take=(a,t='dashboard')=>data.filter(r=>r.task===t&&r.arm===a).sort((a,b)=>a.block-b.block);
const fixed=n=>n.toFixed(1),delta=n=>(n>0?'+':'')+fixed(n);
function table(id,heads,rows){el(id).innerHTML='<table><thead><tr>'+heads.map(h=>'<th>'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr'+(r[0]===names.auto?' class="focus"':'')+'>'+r.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')+'</tbody></table>'}
const base=el('baseline'),method=el('metric');
for(const [a,v] of Object.entries(names))if(a!=='auto')base.add(new Option(v,a));
function update(){
 const x=take(base.value),y=take('auto'),k=method.value,X=sum(x,k),Y=sum(y,k),pct=n=>fixed(100*n/45)+'%',int=n=>n>0?'+'+n:n;
 el('summary').innerHTML='<div><em>'+names[base.value]+'</em><strong>'+pct(X)+'</strong>'+X+' / 45 pairs</div><div><em>Hosts + project guidance</em><strong>'+pct(Y)+'</strong>'+Y+' / 45 pairs</div><div><em>Difference</em><strong>'+delta((Y-X)*100/45)+'</strong>percentage points</div><p>Hidden selections archived after a filter change in '+sum(x,'hidden')+' of 5 comparison builds and '+sum(y,'hidden')+' of 5 project builds.</p>';
 const score=(r,l)=>Number(r[l])+(k==='revised'&&l==='recovery'?Number(r.alternate):0);
 const dots=vals=>'<span class="dots">'+vals.map(n=>'<i aria-hidden="true" class="'+(n?'y':'n')+'"></i>').join('')+'<b>'+vals.reduce((a,b)=>a+b,0)+'/5</b></span>';
 table('cases',['Observation pair',names[base.value],names.auto,'Change'],Object.entries(testNames).map(([l,v])=>{let a=x.map(r=>score(r,l)),b=y.map(r=>score(r,l));return [v,dots(a),dots(b),int(b.reduce((n,z,i)=>n+z-a[i],0))]}));
 table('all',['Setup','Pairs','Score','Core checks','Mean input tokens'],Object.entries(names).map(([a,v])=>{let rs=take(a);return [v,sum(rs,k)+'/45',pct(sum(rs,k)),sum(rs,'core')+'/35',Math.round(sum(rs,'input')/5)]}))
}
base.onchange=method.onchange=update;update();
const binding=(a,t)=>{let rs=take(a,t);return sum(rs,'binding')+'/'+rs.length};
table('media',['Host context','Setup','Viewer','Editor'],['both','pro','flow','impeccable','vercel'].flatMap(a=>(a==='both'?['none','old','skill','project']:['none','project']).map(m=>[({both:'Both hosts',pro:'UI UX Pro Max',flow:'UX Flow',impeccable:'Impeccable',vercel:'Vercel'})[a],({none:'Host only',old:'Original skill',skill:'Renamed skill',project:'Project guidance'})[m],binding(a+'_'+m,'viewer'),binding(a+'_'+m,'editor')])));
let z=data.filter(r=>r.task==='landing');el('static').textContent=sum(z,'static')+' of '+z.length+' static pages stayed noninteractive.';
let nat=data.filter(r=>r.mode==='skill'||r.mode==='old');
el('trace').textContent='Of '+nat.length+' standalone-skill builds, '+sum(nat,'attempt')+' showed a skill read attempt and '+sum(nat,'returned')+' showed recognizable guide content in a tool event. The CLI trace can miss implicit context. A correct answer alone does not establish a read.';
el('cost').textContent='Across the dashboards, project guidance used about '+Math.round((sum(take('auto'),'input')-sum(take('hosts'),'input'))/5)+' additional input tokens per build compared with hosts alone. The project block also occupies context on static tasks.';
</script></html>"""
(root/'Report.html').write_text(html.replace('ROWS',json.dumps(rows)),encoding='utf8')
