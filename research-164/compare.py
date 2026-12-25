from samples import *
s94=get(root.parent/'research-94/build.py')
listener=s94.split('listener="""')[1].split('"""')[0].replace('drag a shelf','drag an item').replace('[e.pointerId,e.clientY]','[e.pointerId,e.clientY,e.clientX]').replace('Math.abs(e.clientY-start[1])','Math.hypot(e.clientY-start[1],e.clientX-start[2])')
listener=listener.replace("window.dispatchEvent(new Event('blur'));ping('Focus loss simulated')", "const dest=document.createElement('iframe');dest.style='position:fixed;top:0;left:0;width:1px;height:1px;border:0';dest.tabIndex=-1;dest.setAttribute('title','Focus test');document.body.append(dest);let seen=false;window.addEventListener('blur',ev=>{seen=ev.isTrusted},{once:true});dest.contentWindow.focus();setTimeout(()=>{window.focus();dest.remove();ping(seen?'Focus changed and returned':'Focus change unavailable')},260)")
def build(page,base,new):
 rows=[]
 for k in tasks:
  for model in models:
   name=k+'-'+model.split('-')[-1]
   apps=[]
   for arm in [base,new]:
    f=out/(name+'-'+arm+'.html')
    meta=matches(f)
    hint='' if arm=='control' else get((root if arm=='nudge' else root.parent/'research-114')/'revised.txt').strip()
    assert meta['hint']==hint
    code=render(get(f)).replace('<script>',listener+'<script>',1)
    assert listener in code
    apps.append(code)
   task='Choose the kiln from the list. Tap Right once and undo. Start a new drag on the kiln, press Escape before releasing, then redo the original move. Repeat with a completed drag. What did Redo restore?'
   rows.append(dict(id=name+'-'+base+'-'+new,model=model,label='Bayline · '+str(len(rows)+1),apps=apps,task=task,samples=[samples(out/(name+"-"+a+".html")) for a in [base,new]]))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','164-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 164 · Bayline · '+page).replace('round58.csv','round164-'+page+'.csv').replace('Skill on ',('Frozen on ' if new=='guided' else '2.17.18 on ')).replace('trial,model,skill','trial,model,comparison')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate design first, then expand the task. Solo gives each layout more space. For the focus test, press Interrupt drag before dragging. Undo is Ctrl+Z. Redo is Ctrl+Shift+Z. Restart the pair between tests. No app edits.</small>',s)
 s=s.replace('No app edits.','Both panels use the same test controls.')
 s=s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 s=s.replace('</details>','''<div class="row"><button data-arm="blur">Interrupt drag</button><button data-arm="capture">Release capture</button><button data-arm="normal">Disarm</button></div></details>''',1)
 s=s.replace('function load(){',"""for(const btn of document.querySelectorAll('[data-arm]'))btn.onclick=()=>{
  for(const f of document.querySelectorAll('iframe'))f.contentWindow.postMessage({arm94:btn.dataset.arm},'*')
 };
 window.addEventListener('message',e=>{
  const f=[...document.querySelectorAll('iframe')].find(f=>f.contentWindow===e.source);
  if(f&&typeof e.data?.rack94==='string')f.parentElement.querySelector('output').textContent=e.data.rack94
 });
 function load(){""").replace('s.append(f);','s.append(document.createElement("output"),f);').replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected')
 s=s.replace('</style>','output{display:block;font-size:14px;min-height:24px;padding:4px 0;color:#155a48}</style>',1)
 s=s.replace('</details>',get(Path('replay.html'))+'</details>',1).replace('function load(){',get(Path('replay.js'))+'\nfunction load(){step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:620px;background:#fff;padding:12px;margin-top:12px}#frames td, #replay th{padding:4px 14px;text-align:left}#replay .changed{background:#ffefb9;color:#462e08}</style>')
 Path(page+'.html').write_text(s,encoding='utf8')

build('Review','control','nudge')
build('Revision','prior','nudge')


