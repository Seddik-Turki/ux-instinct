"""Controlled intervention on one generated revision, never scored as a benchmark output."""
from pathlib import Path
import sys,json,hashlib
here=Path(__file__).resolve().parent
src=here.parent/'research-51'
sys.path.insert(0,str(src))
from dualtab import application,compete,sync_playwright
from review import checkapp,read
stem='folio-sol-r1-skill'
original=src/'pilot'/(stem+'.html')
sandbox=checkapp(original,'folio','gpt-6.1-sol','skill',1)
needle='draft:local});}else{'
patch='draft:local});continue;}else{'
assert sandbox.count(needle)==1
def changed():
 target=here/'intervention.html'
 b=original.read_bytes()
 assert b.count(needle.encode())==1
 edited=b.replace(needle.encode(),patch.encode())
 target.write_bytes(edited)
 target.with_suffix('.json').write_text(json.dumps({'output':hashlib.sha256(edited).hexdigest(),'parent':hashlib.sha256(b).hexdigest()}))
 return target
def test():
 alt=changed()
 rows=[]
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for rep in range(3):
   for rev in (False,True):
    for idx in ([0,1] if (rep+int(rev))%2==0 else [1,0]):
     f=[original,alt][idx]
     with application(b,f,1280) as (tab,errors):
      r=compete(tab,rev)
      assert not errors
      state=json.loads(r['storage'][0][1])
      copies=state['copies']
      r.update(repeat=rep+1,reverse=rev,patched=bool(idx),copies=len(copies),duplicate=any(c['draft']==state['data'][0] for c in copies))
      rows.append(r)
      print(rep,rev,idx,r['overlap'],r['duplicate'],r['success'],flush=True)
      (here/'runs.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
  b.close()
def build():
 rows=read(here/'runs.json')
 records=[]
 for rev in (False,True):
  pair=sorted([r for r in rows if r['repeat']==1 and r['reverse']==rev],key=lambda x:x['patched'])
  assert len(pair)==2
  records.append(dict(id='save-'+str(1+int(rev)),label='Order '+str(1+int(rev)),task='Find Brook 312 and River 873 in the translation and conflict preview. Do they differ? Close the preview and use Reopen. Which version is still primary?',model='Folio',apps=[sandbox,sandbox.replace(needle,patch)],saved=[r['storage'] for r in pair]))
 s=(src/'review.template.html').read_text(encoding='utf8')
 s=s.replace('ux-instinct-51-v1','ux-instinct-52-test-v1').replace('round51.csv','round52.csv').replace('trial,model,skill','trial,model,intervention').replace('Skill on ','Intervention on ').replace('Round 51','52 · Save experiment')
 s=s.replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 s=s[:s.index('Both revisions start')]+'One side has a single manual change to the save logic. Both use the same generated app. Each opens at the first observed save for that typing order. This is a separate diagnostic. '+s[s.index('Storage and exclusive'):]
 s=s.replace('Switching trials or restarting clears both apps.','Restart restores the captured snapshots.')
 (here/'Compare.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 test()
 build()
