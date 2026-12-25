from pathlib import Path
import re,json,hashlib
root=Path.cwd()
get=lambda p:p.read_text(encoding='utf8')
read=lambda p:json.loads(get(p))
sha=lambda b:hashlib.sha256(b).hexdigest()
ref=root.parent/'research-206'
rows=[]
for k,v in [(195,'2.17.40'),(197,'2.17.41'),(203,'2.17.43')]:
 folder=root.parent/f'research-{k}'
 original=json.JSONDecoder().raw_decode(get(folder/'Review.html').split('const records=',1)[1])[0]
 assert len(original)==4
 for old in original:
  stem=old['id'].split('-control-nudge')[0]
  samples=[]
  for arm in ['control','nudge']:
   name=stem+'-'+arm
   pair={}
   for method in ['keys','browser']:
    d=read(root/(str(k)+'-'+name+'.'+method))
    assert d['name']==name and d['kind']==method and not d.get('issue') and not d['errors'] and len(d['steps'])==6
    assert d['source']==sha((folder/'outputs'/(name+'.html')).read_bytes())
    assert d['probe']==sha(get(ref/'sent.py').encode())
    pair['sent'+method]=d['steps']
   samples.append(pair)
  rows.append(dict(id='s'+str(k)+'-'+old['id'],model=old['model'],label=old['label'],version=v,apps=old['apps'],samples=samples,task='Use the first conversation. Send Signal 419, then click into chat and type Amber 715. Undo twice and redo twice. Look for the sent message reappearing in the draft.'))
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','209-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 209 · Undo after Send').replace('round58.csv','round209.csv').replace("'Skill on '+labels","records[index].version+' on '+labels")
s=re.sub(r'<small>Both revisions.*?</small>','<small>These designs appeared previously. Rate the interaction separately. Recordings show the original apps. The live sandbox simulates storage and can behave differently.</small>',s)
html=get(ref/'replay.html')
html=re.sub(r'<option [^>]+>[^<]*</option>',lambda m:m[0] if 'value="sent' in m[0] else '',html)
js=get(ref/'replay.js')
js=js[:js.index(' const mode=')]+""" const mode=$('method').value,count=6;
"""+js[js.index(" if(mode.startsWith('sent'))"):js.index(" if(mode==='unfinished')")]+js[js.index(" $('backStep').disabled"):]
s=s.replace('</details>',html+'</details>',1).replace('function load(){','function load(){\n step=0;drawSequence();')
s=s.replace('function load(){',js+'\nfunction load(){')
s=s.replace('</style>','#replay{max-width:680px;background:white;padding:14px;border:1px solid #ddd;border-radius:12px;margin:10px 0}#replay table{width:100%;table-layout:fixed;text-align:left}#replay td,#replay th{padding:8px 3px;overflow-wrap:anywhere}#replay .changed{background:#fff0b8;color:#472e00;font-weight:bold}</style>')
s=s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected').replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
Path('Review.html').write_text(s,encoding='utf8')
