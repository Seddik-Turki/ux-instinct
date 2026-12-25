from pathlib import Path
old=Path('../research-33')
s=(old/'review.template.html').read_text(encoding='utf8').replace('33-v1','38-v1').replace('round33','round38').replace('Round 33','Round 38')
s=s.replace('Changing trials restarts both apps.','Reopen simulates abrupt closure and restores the last local writes on that side. Switching trials or restarting clears both apps.')
s=s.replace('<button id="reset">','<button id="next">Next unrated</button><button id="reset">')
s=s.replace('function load(){',r"""const pending=new Map();
function renderFrame(f,src,pairs){
 f.srcdoc=src.replace('__SAVED__',()=>JSON.stringify(pairs).replaceAll('<','\\u003c'))
}
addEventListener('message',e=>{
 const item=pending.get(e.source);
 if(!item||e.data?.type!=='snapshot-38'||!Array.isArray(e.data.pairs))return;
 if(!e.data.pairs.every(t=>Array.isArray(t)&&t.length===2&&t.every(x=>typeof x==='string')))return;
 pending.delete(e.source);
 if(!item.f.isConnected)return;
 renderFrame(item.f,item.src,e.data.pairs);item.button.disabled=false
})
$('next').onclick=()=>{
 for(let j=1;j<=records.length;j++){
  const k=(index+j)%records.length;
  if(k!==index&&!(ballots[k].behavior&&ballots[k].design)){
   $('trial').value=k;index=k;load();return
  }
 }
}
function load(){
 pending.clear();""")
s=s.replace("save();let v=ballots[index];","save();$('next').disabled=!ballots.some((v,i)=>i!==index&&!(v.behavior&&v.design));let v=ballots[index];")
s=s.replace('s.append(f);requestAnimationFrame',"""const button=document.createElement('button');button.textContent='Reopen '+labels[i];button.dataset.reopen=labels[i];
 button.onclick=()=>{if(!f.contentWindow)return;button.disabled=true;const token={f,src,button},source=f.contentWindow;pending.set(source,token);
 source.postMessage('read-storage-38','*');setTimeout(()=>{if(pending.get(source)===token){pending.delete(source);button.disabled=false;$('saved').textContent='Reopen timed out. Try again.'}},2200)};
 s.querySelector('.row').append(button);
 s.append(f);requestAnimationFrame""").replace('f.srcdoc=src});','renderFrame(f,src,[])});')
assert 'f.srcdoc=src});' not in s and s.count('renderFrame(')==3
Path('review.template.html').write_text(s,encoding='utf8')
Path('verify.py').write_bytes((old/'verify.py').read_bytes())
