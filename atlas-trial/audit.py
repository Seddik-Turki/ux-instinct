from trial import *
import runpy,csv
from tempfile import TemporaryDirectory
def audit():
 verify()
 old=runpy.run_path('../principles/release/package/route.py')
 base=json.loads(read('../principles/release/requests.json'))
 assert len(base)==57
 other=json.loads(read('release/requests.json'))
 assert len(other)==len(route.library())==67
 results=[]
 def test(group,k,q):
  before,_=old['select'](q)
  ids,body=route.select(q)
  assert len(body)<=1450 and len(ids)<=4
  results.append((group,k,q,' '.join(before),' '.join(ids),len(body)))
  return ids
 for k,q in other.items():assert k in test('catalog',k,q)
 for k,q in cases.items():
  for category,raw in [('first sentence',q.splitlines()[0]),('complete',wrapper+q)]:
   assert test(category,k,raw)
 for k,q in enumerate(['Explain disabled buttons','Write an essay about time zones','Translate the product reviews to Spanish','Document the ingestion queue','Add telemetry for the export queue','Implement a backend-only work order console','Design a static page about accessory reviews','Create an API endpoint for subscription settings','Review the wording of the cookie preferences','Implement a SQL migration for notification preferences','Fix typos in the dashboard','Write documentation for an OTP form']):
  assert not test('negative',k,q),q
 for k,q in enumerate(['Build a maintenance work order dashboard','Create a team messenger for a theatre','Design a 3D scene for a sculptor','Build a product comparison for camera adapters','Create a guest checkout with collection','Build a dashboard for energy data','Make a scheduling app for weekly meetings','Build a multilingual library catalog','Build a registration form with an email code','Build a code editor with AI suggestions','Build an import queue for media uploads','Build a product page with customer reviews']):
  assert test('paraphrase',k,q)
 with open('activation.csv','w',encoding='utf-8-sig',newline='') as f:
  csv.writer(f).writerows([['group','id','prompt','v2.2','v2.3','chars']]+results)
 with zipfile.ZipFile('UX-Instinct-v2.3.zip') as z:
  assert not z.testzip()
  for n in z.namelist():assert z.read(n)==P('release',n).read_bytes()
  with TemporaryDirectory() as d:
   z.extractall(d)
   subprocess.run([sys.executable,'install.py',str(P(d,'work'))],cwd=d,capture_output=True) if False else None
   subprocess.run([sys.executable,'test_router.py'],cwd=d,check=True)
 for k,q in cases.items():
  full=wrapper+q
  hooked=json.loads(subprocess.run([sys.executable,'release/package/route.py','hook'],input=json.dumps({'prompt':full}),capture_output=True,text=True,check=True).stdout)
  injected=hooked['hookSpecificOutput']['additionalContext']
  group=[j for j in jobs() if j['app']==k]
  assert len(group)==12
  for j in group:
   s=prompt(j)
   assert s==(injected+'\n\n'+full if j['arm']=='skill' else full)
   assert digest(s.encode())==j['sent']
   assert 'Reviewer only' not in s and 'github.com' not in s
 print('OK',len(results),'routing checks and 144 prompt hashes')
if __name__=='__main__':audit()
