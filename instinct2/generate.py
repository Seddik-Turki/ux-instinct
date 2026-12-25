import itertools,sys,hashlib,json,random,subprocess,tempfile,time,zipfile,concurrent.futures as cf,re,shutil
from pathlib import Path as P
sys.path.insert(0,'frozen/package')
import route
models=['gpt-6.2-astra','gpt-6.1-sol']
cases={
'desk':("Build a customer support chat workspace for a subscription coffee company. Include the conversation inbox, customer accounts, order history, ticket status, agent replies and internal notes.",
"""window.db.threads is an array of 12 {id,name,email,plan,subject,status,orders:[{ref,total,date}],messages:[{kind,text,time}]}. status is Open, Pending or Closed. kind is customer, reply or note. db.post(id,kind,text) and db.status(id,status) return Promises resolving to the updated thread. These operations also update db.threads. Analytics attributes: data-thread="id" on each conversation opener, data-body on the reply field, data-send on the reply action."""),
'press':("Build a publishing workspace for a travel magazine. Include an article library, document editor, bylines, sections, drafts, saving, preview and publication.",
"""window.db.articles is an array of 15 {id,title,author,section,body,state,updated}. body is plain text. state is Draft, Review or Published. db.save(id,patch) accepts any subset of the article fields and returns a Promise resolving to the updated article. It also updates db.articles. Analytics attributes: data-article="id" on each article opener, data-body on the editable article body, data-save on the save action."""),
'orders':("Build a fulfillment dashboard for a home goods distributor with an orders table, search, status filters, pagination, order details, shipment data and bulk status updates.",
"""window.db.orders is an array of 84 {id,customer,email,city,status,date,carrier,tracking,items:[{name,qty,price}],total}. status is New, Packed or Shipped. db.update(ids,status) takes an array of IDs and returns a Promise resolving to updated orders. It also updates db.orders. Analytics attributes: data-search on the query field, data-open="id" on the detail opener, data-pick="id" on the order selector, data-next on the next page action."""),
'shop':("Build an outdoor equipment store with a product catalog, categories, product details, shopping cart, quantity changes, removal, discount codes, checkout and order receipts.",
"""window.db.products is an array of 24 {id,name,category,price,stock,description,icon}. icon is a Unicode character. Code TRAIL10 gives 10% off. db.buy(lines,code) takes [{id,qty}] and a string, returns a Promise resolving to {ref,total}, and updates stock. No money changes hands. Analytics attributes: data-add="id" on the add action, data-product="id" on the detail opener, data-cart on the cart opener, data-plus="id", data-minus="id", data-remove="id" on line actions.""")}
def digest(data):return hashlib.sha256(data).hexdigest()
def prompt(k):
 brief,api=cases[k]
 return """Return one complete self-contained HTML file with inline CSS and classic JavaScript in a single fenced html block. No tools, external dependencies, network calls or explanations. The runtime provides the following API before your script runs. IDs and dates are strings. Prices and totals are numbers in USD. The id placeholder in an analytics attribute means the actual record ID. No server code needed.\n"""+api+'\nFINAL TASK\n'+brief


def verify():
 assert digest(P('UX-Instinct-v2.zip').read_bytes())=='26ebe02299b563718bca322b7ba71fd149b2761be64e18ca61b40213c5541ac4'
 with zipfile.ZipFile('UX-Instinct-v2.zip') as z:
  for f in z.namelist():assert P('frozen',f).read_bytes()==z.read(f)
 for f,d in json.loads(P('lock.json').read_text()).items():assert digest(P(f).read_bytes())==d,f
def jobs():
 work=list(itertools.product(cases,models,['alone','skill'],range(1,4)))
 random.Random(87179).shuffle(work)
 for i,(k,m,a,n) in enumerate(work):
  raw=prompt(k);s=route.prepare(raw) if a=='skill' else raw
  yield dict(id=k+f'{i+100:03}',app=k,model=m,arm=a,rep=n,raw=digest(raw.encode()),sent=digest(s.encode())),s
def run(pair):
 job,s=pair;uid=job['id'];p=P('runs',uid)
 if p.with_suffix('.json').exists():return
 for i in range(3):
  with tempfile.TemporaryDirectory() as d:
   try:
    c=subprocess.run([shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',d,'--ignore-user-config','-m',job['model'],'-c','model_reasoning_effort="low"','--json','-'],cwd=d,input=s,encoding='utf8',capture_output=True,errors='replace',timeout=420)
    ev=[json.loads(l) for l in c.stdout.splitlines() if l.startswith('{')]
    a=[e['item']['text'] for e in ev if e['type']=='item.completed' and e['item']['type']=='agent_message']
    if a:break
    error=str([e.get('message') for e in ev if e['type']=='error'])[:230]
   except subprocess.TimeoutExpired:error='timeout'
   with open('provider.log','a',encoding='utf8') as f:f.write(f'{uid} {i} {error}\n')
   print(uid,error,flush=True);time.sleep(4)
 else:return
 answer=a[-1];fence=chr(96)*3
 match=re.search(fence+r'(?:html)?\s*([\s\S]*)'+fence,answer,re.I)
 code=(match[1] if match else answer).encode()
 p.with_suffix('.html').write_bytes(code)
 p.with_suffix('.json').write_text(json.dumps(dict(sha=digest(code),usage=next((e['usage'] for e in ev if 'usage' in e),{}),sent=job['sent'],fenced=bool(match))))
 print(uid,flush=True)
if __name__=='__main__':
 verify()
 with cf.ThreadPoolExecutor(9) as pool:list(pool.map(run,jobs()))

