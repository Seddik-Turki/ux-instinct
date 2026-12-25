from common import *
s94=get(root.parent/'research-94/build.py')
listener=s94.split('listener="""')[1].split('"""')[0].replace('drag a shelf','drag an instrument').replace('[e.pointerId,e.clientY]','[e.pointerId,e.clientY,e.clientX]').replace('Math.abs(e.clientY-start[1])','Math.hypot(e.clientY-start[1],e.clientX-start[2])')
def build(page,base,new):
 rows=[]
 for k in tasks:
  for model in models:
   name=k+'-'+model.split('-')[-1]
   apps=[]
   for arm in [base,new]:
    f=out/(name+'-'+arm+'.html')
    meta=matches(f)
    hint='' if arm=='control' else get(root/'revised.txt').strip()
    assert meta['hint']==hint
    code=render(get(f)).replace('<script>',listener+'<script>',1)
    apps.append(code)
   task='Select Drum kit in the list and press Right. Try Tab from the show name and move the kit with the arrows. In top view, does Up move it up? Check text spacing in Both and Solo. Then drag the blue drum kit and release. Start another drag, press Escape while holding the button, move farther and release. Did only the second move disappear? Undo and redo the first move. Try the top view and edit the show name. Test an interruption below by dragging at least 22 pixels. Each side disarms once triggered. Restart pair to start over.'
   rows.append(dict(id=name+'-'+base+'-'+new,model=model,label='Soundcheck · '+str(len(rows)+1),apps=apps,task=task))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','113-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 113 · Soundcheck · '+page).replace('round58.csv','round113-'+page+'.csv').replace('Skill on ',('Frozen on ' if new=='guided' else 'Revised on ')).replace('trial,model,skill','trial,model,comparison')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate design first, then expand the task. Solo gives each stage more space. The optional interruption buttons simulate focus loss or release an actual pointer capture. No app edits.</small>',s)
 s=s.replace('No app edits.','Both panels use the same test controls.')
 s=s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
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

build('Review','control','nudge')
