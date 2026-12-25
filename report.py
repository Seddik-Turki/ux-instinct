"""Create a standalone comparison explorer from scored artifacts."""
from pathlib import Path
import json,csv
rows=list(csv.DictReader(open('results.csv')))
extra=[]
for group in ['native','inline']:
 for p in sorted(Path(group).glob('*.json')):
  j=json.loads(p.read_text());pairs=j['score']['pairs']
  extra.append([group,p.stem,sum(map(all,pairs.values())),len(pairs)])
assert len(rows)==82 and len(extra)==12
html="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>UX Instinct · Benchmark</title>
<style>
*{box-sizing:border-box}body{background:#f9f8f2;color:#193734;font:17px/1.55 'Segoe UI',sans-serif;margin:auto;padding:4vw;max-width:1200px}header{border-top:4px solid;padding:18px 0;font:14px Consolas;letter-spacing:.09em}h1,h2{font:normal clamp(38px,6vw,72px)/1.05 Georgia;letter-spacing:-.03em;margin:22px 0}h2{font-size:32px;letter-spacing:0;margin-top:40px}p{max-width:78ch}small{font:14px Consolas}label{font-weight:600}select{font:inherit;color:inherit;background:white;padding:8px;max-width:100%}article{background:#103e38;color:#fff;padding:26px;margin:20px 0}article strong{color:#efc181;font:48px Georgia;display:block}article p{margin:5px 0}.row{display:grid;grid-template-columns:minmax(180px,30%) 1fr 72px;gap:15px;align-items:center;margin:12px 0}i{height:18px;background:#e1e5da}b.bar{display:block;height:100%;background:#688d84}.hl b.bar{background:#b54a18}.hl{font-weight:bold}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-size:16px}th,td{border-bottom:1px solid #c4d5ca;padding:9px;text-align:left}th{background:#e1e5da}a{color:#086059}footer{padding:35px 0}details{margin:20px 0}summary{cursor:pointer;font-weight:600}@media(max-width:600px){.row{grid-template-columns:128px 1fr 50px;font-size:14px;gap:8px}article{padding:16px}table{font-size:14px}}
</style>
<header>UX INSTINCT　 /　 EVALUATION 01　 /　 16 DEC 2026</header>
<h1>What changed with<br>UX Instinct?</h1>
<p>Five independently generated dashboards per setup. Every build got the same screen and service. Each of nine behaviors requires two checks to pass. Compare the same two host skills with and without extra guidance.</p>
<label for="base">Compare the combined setup against </label><select id="base"></select>
<article aria-live=polite id="headline"></article>
<div id="bars"></div>
<p>“Hosts” means selected UI UX Pro Max and UX Flow guidance. The detailed checklist uses 736 tokens and the companion uses 740 by the reference tokenizer. All main runs received text directly. Small samples and a shared fixture limit generalization.</p>
<h2>Where the scores differ</h2>
<div class=scroll id="bycase"></div><p>Counts show successful builds out of five. The frozen test may miss a useful error shown outside the expected status element. A discard confirmation can also block two journeys. The replay credited visible errors elsewhere. With that change, hosts scored 41/45, hosts plus UX Instinct scored 45/45, and the detailed checklist also scored 45/45.</p>
<p><strong>Decision.</strong> The companion helped preserve selection boundaries. Without that pair the frozen advantage disappears. No measured gain over the tailored checklist. Ship the reusable guidance with a clear example, without a broad performance promise.</p><h2>Does it transfer?</h2><p>Each row compares two generated viewers and two editors per condition. The viewer expects F to toggle fullscreen. The editor already uses F to frame a selection. The repeat test depends on the same shortcut.</p><div id="transfer" class=scroll></div>
<h2>What happens after installation?</h2><p>Separate one-off probes with project-local skills. Auto means the prompt did not name UX Instinct. “Inline” is the single-file install. A passing outcome alone does not prove the skill loaded.</p><div id="diag" class=scroll></div>
<footer><a href="REPLAY.md">Replay</a>　<a href="RESULTS.md">Full results</a>　<a href="METHOD.md">Methods</a>　<a href="results.csv">Raw scores</a>　<a href="README.md">Installation</a></footer>
<script>
const rows=DATAHERE, nativeCases=NATIVEHERE;
const names={bare:"No extra guidance",instinct:"UX Instinct",pro:"UI UX Pro Max",flow:"UX Flow",both:"Hosts",generic:"Hosts + brief checklist",matched:"Hosts + detailed checklist",combined:"Hosts + UX Instinct"};
const by=id=>document.getElementById(id),take=(a,t='dashboard')=>rows.filter(x=>x.arm===a&&x.task===t),sum=(r,k='score')=>r.reduce((s,x)=>s+Number(x[k]),0),n=a=>sum(take(a));
function table(id,head,body){by(id).innerHTML='<table><thead><tr>'+head.map(x=>'<th>'+x+'</th>').join('')+'</tr></thead><tbody>'+body.map(r=>'<tr>'+r.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')+'</tbody></table>'}
const sel=by('base');
for(let a of ['both','matched','generic','bare','pro','flow','instinct'])sel.add(new Option(names[a],a))
function update(){let a=sel.value,d=100*(n('combined')-n(a))/45;
by('headline').innerHTML='<strong>'+(d>0?'+':'')+d.toFixed(1)+' points</strong><p>Hosts + UX Instinct passed '+n('combined')+' of 45 behavior pairs. '+names[a]+' passed '+n(a)+'.</p>';
table('bycase',['Behavior',names[a],'Hosts + UX Instinct','Change'],['history','reload','focus','page selection','selection boundary','draft','repeat','recovery','late save'].map(k=>{let b=sum(take(a),k),c=sum(take('combined'),k);return [k,b,c,c-b]}))}
sel.onchange=update;update();
for(let [a,title] of Object.entries(names)){let pct=(100*n(a)/45).toFixed(1);by('bars').insertAdjacentHTML('beforeend','<div class="row '+(a==='combined'?'hl':'')+'"><span>'+title+'</span><i><b class="bar" style="width:'+pct+'%"></b></i><span>'+pct+'%</span></div>')}
table('transfer',['Host','Viewer pairs / 8','Editor pairs / 8'],['both','pro','flow','vercel','impeccable'].map(a=>[names[a]||a,...['viewer','editor'].map(t=>sum(take(a,t))+' → '+sum(take(a==='both'?'combined':a+'+ux',t)))]));
table('diag',['Package','Task, host and invocation','Pairs passed'],nativeCases.map(([p,n,s,m])=>[p,n,s+' / '+m]))
</script></html>"""
Path('Report.html').write_text(html.replace('DATAHERE',json.dumps(rows)).replace('NATIVEHERE',json.dumps(extra)),encoding='utf8')

