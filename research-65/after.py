from extend import *
def make():
 records=[]
 for mode in ['retired','stale']:
  for m in ['sol','astra']:
   key='folio2-'+m+'-guided'
   apps=[];states=[];truth=[]
   for d in [out,rev]:
    f=d/(key+'.html')
    meta=matches(f)
    if mode=='stale' and d==out:data=read(f.with_suffix('.edit'))[mode]
    else:data=read(f.with_suffix('.extension'))[mode]
    assert not data['errors'] and 'review' not in data and data['shared']
    html=render(get(f))
    if m=='astra' and d==rev:
     data=read(f.with_suffix('.idb'))[mode]
     data['pairs']=[['Folio replay notes',json.dumps(data['notes'])]]
     html=html.replace('</script>', '</script><script>'+get(root/'memory.js')+'</script>',1)
    states.append(data['pairs']);truth.append(dict(values=data['final']['values'],filed=data['filed']))
    apps.append(html)
   task='The entry “Clay forms 781” was filed in another tab. In the older tab you '+('moved the cursor without changing any words. Check Continue draft for a phantom copy and Archive for the filed entry.' if mode=='retired' else 'added “plus ochre” at the end. Check Continue draft for the new words and Archive for the original entry.')
   records.append(dict(id=key+'-'+mode,label=('Cursor only' if mode=='retired' else 'More writing')+' · '+str(len(records)+1),apps=apps,saved=states,task=task,model=meta['model']))
   (root/(key+'-'+mode+'.expected')).write_text(json.dumps(truth))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','65-after-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 65 · Filed').replace('round58.csv','round65-after.csv')
 s=s.replace('Skill on ','Revision on ').replace('trial,model,skill','trial,model,revision').replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.', 'Both versions use the portable skill. One had revised project instructions. These views replay stored states after two tabs were closed. Browser storage including the IndexedDB operations used here is simulated.').replace('Switching trials or restarting clears both apps.', 'Restart restores the saved versions.')
 (root/'After.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':make()
