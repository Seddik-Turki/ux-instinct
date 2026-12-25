from preview import *
from exercise import marker,draft
from samples import samples
def build(page,base):
 rows=[]
 for k in tasks:
  for m in models:
   apps=[];sequences=[]
   name=k+'-'+m.split('-')[-1]
   for arm in [base,'nudge']:
    f=out/(name+'-'+arm+'.html')
    meta=matches(f)
    assert meta['model']==m and meta['arm']==('nudge' if arm=='prior' else arm)
    expected='' if arm=='control' else get((root.parent/'research-145' if arm=='prior' else root)/'revised.txt').strip()
    assert meta['hint']==expected
    apps.append(preview(f))
    sequences.append(samples(f))
   task='In Velvet Basil, type a chat draft. Edit the care instructions and try Undo, then Redo. Save the care instructions, increase the quantity and switch batches. Return and use Reopen. Did you keep both edits? Try sending offline and writing another draft before reconnecting. Click Send and immediately type another message without clicking back.'
   rows.append(dict(id=name+'-'+base+'-nudge',model=m,label='Glasshouse · '+str(len(rows)+1),task=task,apps=apps,samples=sequences))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','150-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 150 · Glasshouse · '+page).replace('round58.csv','round150-'+page+'.csv').replace('Skill on ','2.17.28 on ')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate design first. Previews simulate storage and communication between editors. Focus can differ here. Recorded tests use original files. Try Up and Down on the quantity. Try Edit and resume or Close while offline. Simultaneous history tests are unavailable when care opens in a dialog. Use the recorded tests to check undo and recovery. Reopen simulates a fresh tab on one side. Restart pair clears both panels.</small>',s)
 s=s.replace('</details>',get(root/'replay.html')+'</details>',1).replace('function load(){',get(root/'replay.js')+'\nfunction load(){\n step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:660px;padding:14px;margin:10px 0;background:white;border:1px solid #cecfc9;border-radius:12px}#replay table{width:100%;table-layout:fixed;text-align:left;margin:12px 0;border-collapse:collapse}#replay td,#replay th{padding:8px 4px;overflow-wrap:anywhere;border-bottom:1px solid #ddd}#replay th:first-child{width:20%}#replay .changed{background:#ffefb9;color:#462e08;font-weight:bold}</style>',1)
 s=s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected').replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 Path(page+'.html').write_text(s,encoding='utf8')
for page,base in [('Review','control'),('Revision','prior')]:build(page,base)








