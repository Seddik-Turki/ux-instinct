from pathlib import Path
import json
listener="""<script>
(()=>{
 let mode='',start=null,owner=null;
 const ping=text=>parent.postMessage({rack94:text},'*');
 addEventListener('message',e=>{
  if(e.source!==parent||!['normal','blur','capture'].includes(e.data?.arm94))return;
  mode=e.data.arm94;start=owner=null;
  ping(mode==='normal'?'Normal drag':(mode==='blur'?'Focus loss':'Capture loss')+' armed · drag a shelf')
 });
 addEventListener('pointerdown',e=>{if(e.target.closest('canvas'))start=[e.pointerId,e.clientY]},true);
 addEventListener('gotpointercapture',e=>{owner=e.target},true);
 addEventListener('pointermove',e=>{
  if(!start||!mode||mode==='normal'||start[0]!==e.pointerId||Math.abs(e.clientY-start[1])<22)return;
  const kind=mode;mode='';start=null;
  queueMicrotask(()=>{
   if(kind==='blur'){window.dispatchEvent(new Event('blur'));ping('Focus loss simulated')}
   else if(owner?.hasPointerCapture(e.pointerId)){owner.releasePointerCapture(e.pointerId);ping('Capture released')}
   else ping('No capture to release')
  })
 },true);
 for(const k of ['pointerup','pointercancel'])addEventListener(k,()=>{start=owner=null},true)
})();
</script>"""
for page in ['Review','Revision']:
 s=Path('../research-88/'+page+'.html').read_text(encoding='utf8')
 i=s.index('const records=')+len('const records=')
 records,n=json.JSONDecoder().raw_decode(s[i:])
 for rec in records:
  rec['task']='Move the middle shelf, undo it, then arm an interruption below. Drag the same shelf at least 22 pixels in the other direction. Keep moving after the interruption and release. Did the original height hold? Does Redo restore the first move? Try another drag. Each side disarms after one interruption. Focus loss uses a simulated window event. Capture loss requires a captured pointer.'
  rec['apps']=[src.replace('<script>',listener+'<script>',1) for src in rec['apps']]
 s=s[:i]+json.dumps(records).replace('<',r'\u003c')+s[i+n:]
 s=s.replace('instinct-88-','instinct-94-').replace('Round 88 · Rackhouse','Round 94 · Interrupted drags').replace('round88-','round94-')
 s=s.replace('</details>','''<div class="row"><button data-arm="blur">Simulate focus loss</button><button data-arm="capture">Release capture</button><button data-arm="normal">Disarm</button></div></details>''',1)
 s=s.replace('function load(){',"""for(const btn of document.querySelectorAll('[data-arm]'))btn.onclick=()=>{
  for(const f of document.querySelectorAll('iframe'))f.contentWindow.postMessage({arm94:btn.dataset.arm},'*')
 };
 window.addEventListener('message',e=>{
  const f=[...document.querySelectorAll('iframe')].find(f=>f.contentWindow===e.source);
  if(f&&typeof e.data?.rack94==='string')f.parentElement.querySelector('output').textContent=e.data.rack94
 });
 function load(){""").replace('s.append(f);','s.append(document.createElement("output"),f);').replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected')
 s=s.replace('</style>','output{display:block;font-size:14px;min-height:24px;padding:4px 0;color:#155a48}</style>',1)
 Path(page+'.html').write_text(s,encoding='utf8')

