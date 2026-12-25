"""Create an offline, self-contained comparison."""
import pathlib,csv,json
base=pathlib.Path(__file__).resolve().parent
rows=list(csv.DictReader((base/'scores.csv').open()))
assert len(rows)==128
html="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>UX Instinct · Context experiment</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f8f7f1;color:#163932;font:17px/1.55 'Segoe UI',sans-serif}main{width:min(1100px,91%);margin:auto;padding-bottom:55px}header{border-top:5px solid;padding:22px 0;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}header,small{font:600 13px Consolas,monospace;text-transform:uppercase;letter-spacing:1px}h1,h2{font:normal clamp(42px,6vw,76px)/1.04 Georgia;letter-spacing:-.04em;margin:22px 0}h2{font-size:34px;margin-top:46px}p{max-width:78ch}select{background:white;color:inherit;font:inherit;max-width:100%;padding:8px;border:1px solid #52736a;border-radius:5px}label{display:inline-grid;margin:0 20px 10px 0;gap:6px}aside{background:#103e38;color:white;display:grid;grid-template-columns:repeat(3,1fr);gap:25px;padding:30px;margin:16px 0}aside b{display:block;font:normal clamp(30px,4vw,52px) Georgia;color:#ffd58a}aside p{grid-column:1/-1;border-top:1px solid #6c9891;margin:0;padding-top:17px}section{overflow:auto}table{width:100%;border-collapse:collapse;font-size:16px;text-align:left}th,td{padding:10px;border-bottom:1px solid #cbd7cf}th{background:#e2ebdf}.selected{background:#f7e6c3}a{color:#085e51;margin-right:20px}footer{margin-top:36px;border-top:2px solid;padding:16px 0}.bar{display:grid;grid-template-columns:120px 1fr 90px;align-items:center;gap:12px;margin:12px 0}.bar span{background:#dce5db;height:16px}.bar i{height:100%;background:#518179;display:block}.hot i{background:#b15422}.note{font-size:15px;color:#476056}@media(max-width:650px){aside{grid-template-columns:1fr;gap:14px;padding:20px}.bar{grid-template-columns:70px 1fr 72px;gap:8px}table{font-size:15px}td,th{padding:8px}label{display:grid;margin-right:0}}
</style>
<main><header><span>UX Instinct / Experiment 03</span><span>128 builds · Codex</span></header>
<h1>How short can the rules be?</h1>
<p>Every build got an ordinary application prompt. We varied only the local project setup within each comparison. Full includes the original skill and project instructions. Lean and Micro place a shorter set of rules directly in AGENTS.md.</p>
<label>Compare against Full<select id="mode"><option value="micro">Micro · 80 tokens</option><option value="lean">Lean · 143 tokens</option><option value="none">No project guidance</option></select></label>
<label>Task group<select id="filter"><option value="all">All tasks</option><option value="both">Dashboard with host guidance</option><option value="bare">Dashboard alone</option><option value="viewer">Media viewer</option><option value="editor">Editor</option><option value="landing">Static page</option></select></label>
<aside id="top" aria-live="polite"></aside>
<p id="decision"></p>
<h2>Where the tokens went</h2><div id="bars"></div>
<p class="note">Bars show the median added input relative to the same request with no project guidance. Session variation can exceed the size of the instructions. The table shows means for the full request.</p><section id="cost"></section>
<h2>Interaction checks</h2><p>Both observations must succeed for a pair to pass. Each row shows successful builds out of those tested. The dashboard replay also accepts an error shown outside the original status area.</p><section id="checks"></section>
<h2>How to read the result</h2><p>Each setup has five dashboards with host guidance, five without, ten viewers, ten editors and two static pages. One model generated the code for fixed screens. Repeated builds share a task, so a tie cannot establish general equivalence. The focused F and repeat checks overlap. The dashboard assumes that filtering clears hidden selections.</p>
<footer><a href="RESULTS.md">Results</a><a href="scores.csv">Raw scores</a><a href="README.md">Methods</a></footer></main>
<script>
const data=PAYLOAD,choice=CHOICE,el=id=>document.getElementById(id),modes=['none','full','lean','micro'],title=s=>s[0].toUpperCase()+s.slice(1);
const sum=(a,k)=>a.reduce((s,r)=>s+Number(r[k]),0),avg=(a,k)=>sum(a,k)/a.length,med=xs=>{xs.sort((a,b)=>a-b);return (xs[Math.floor(xs.length/2)]+xs[Math.floor((xs.length-1)/2)])/2};
function table(id,headers,rows){el(id).innerHTML='<table><thead><tr>'+headers.map(h=>'<th>'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr class="'+(r[0]===title(el('mode').value)?'selected':'')+'">'+r.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')+'</tbody></table>'}
const fields=['history','reload','focus','page selection','selection boundary','draft','repeat','recovery','late save','state sync','typing','binding','static'];
function update(){
 const a=el('mode').value,f=el('filter').value;
 const rows=m=>data.filter(r=>r.mode===m&&(f==='all'||r.task===f||r.task==='dashboard'&&r.host===f)).sort((x,y)=>(x.task+x.host+x.block).localeCompare(y.task+y.host+y.block));
 const full=rows('full'),x=rows(a),base=rows('none'),delta=m=>med(rows(m).map((r,i)=>r.input-base[i].input));
 const frac=(r,k='passed')=>sum(r,k)+'/'+sum(r,'eligible'),pct=v=>(100*v).toFixed(1)+'%';
 el('top').innerHTML='<div>Median overhead saved<b>'+pct(1-delta(a)/delta('full'))+'</b></div><div>Mean input saved<b>'+Math.round(avg(full,'input')-avg(x,'input'))+'</b></div><div>Input + output saved<b>'+pct(1-avg(x,'tokens')/avg(full,'tokens'))+'</b></div><p>'+title(a)+' passed '+frac(x)+' pairs. Full passed '+frac(full)+'. Each setup has '+x.length+' builds in this view.</p>';
 el('decision').textContent='Across the full suite, the smallest setup meeting the prespecified performance checks is '+title(choice.choice)+'. See the results for individual tradeoffs.';
 el('bars').innerHTML=modes.slice(1).map(m=>'<div class="bar '+(m===a?'hot':'')+'">'+title(m)+'<span><i style="width:'+Math.max(0,100*delta(m)/Math.max(...modes.map(delta)))+'%"></i></span>'+delta(m)+'</div>').join('');
 table('cost',['Setup','Input','Output','Total','Pairs','Replay','Core','Seconds'],modes.map(m=>{let r=rows(m);return [title(m),...['input','output','tokens'].map(k=>Math.round(avg(r,k))),frac(r),frac(r,'replay'),sum(r,'core')+'/'+sum(r,'features'),avg(r,'seconds').toFixed(1)]}));
 table('checks',['Behavior',...modes.map(title)],fields.filter(k=>x.some(r=>r[k]!=='')).map(k=>[title(k),...modes.map(m=>{let r=rows(m).filter(v=>v[k]!=='');return sum(r,k)+'/'+r.length})]));
}
el('mode').value=choice.choice==='full'?'lean':choice.choice;el('mode').onchange=el('filter').onchange=update;update();
</script></html>"""
(base/'Report.html').write_text(html.replace('PAYLOAD',json.dumps(rows)).replace('CHOICE',(base/'choice.json').read_text()),encoding='utf8')
