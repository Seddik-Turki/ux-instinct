import itertools,sys,hashlib,json,random,subprocess,tempfile,time,zipfile,concurrent.futures as cf,re,shutil
from pathlib import Path as P
sys.path.insert(0,'frozen/package')
import route
models=['gpt-6.2-astra','gpt-6.1-sol']
hosts=['pro','vercel']
cases={
'ledger':('Improve the delete action in this expense tracker. People cleaning up a busy history sometimes pick the wrong entry. Keep the existing workflow quick and preserve the running balance.',
"""After startup #list holds li rows, each has a .delete-btn button with an inline onclick calling global removeTransaction(id). It filters global lexical let transactions (array of {id,text,amount}), calls updateLocalStorage() to write key transactions then init() to replace rows and recompute #balance, #money-plus and #money-minus. Use transactions directly, not window.transactions. #form adds new entries using #text and #amount. Keep existing selectors, data format and add flow."""),
'signup':('Repair form validation in this sign-up page so people can understand mistakes and finish correcting their account details. Keep the existing field rules and visual indicators.',
"""#form has inputs #username (3-15 chars), #email (text, use existing email check), #password (6-25), #password2 (must match). All required. Each parent .form-control holds label, input and small (visible on .error). Global functions showError(input,message), showSuccess(input) set parent class to form-control error or form-control success. Global checkLength(input,min,max), checkEmail(input), checkPasswordsMatch(input1,input2) exist. Existing anonymous submit handler prevents default and checks required but mistakenly only performs detailed checks when some field is blank. No backend, valid submission should stay on page showing success classes. Keep same DOM inputs."""),
'rank':('Make this sortable list usable for someone who struggles to drag rows. Add up and down buttons per person. Keep drag and the existing Check Order feature working.',
"""#draggable-list contains ten fixed li[data-index] slots each with .number and div.draggable[draggable=true] containing p.person-name and an icon. Existing global swapItems(fromIndex,toIndex) swaps the two .draggable nodes between slots by appending them. Drag/drop already calls it. Global lexical const listItems is the array of slots, richestPeople is the correct name order. #check calls checkOrder which compares each .draggable.innerText.trim() to richestPeople[index] and adds .right or .wrong on li. Keep selectors and original drag support."""),
'player':('Improve keyboard use of the video player for people reviewing a clip on a page with other content. Preserve the existing playback controls.',
"""A plain video#video.screen without native controls followed by sibling div.controls with icon-only buttons #play and #stop, range input #progress, and #timestamp. All already wired. Clicking video or play calls global toggleVideoStatus() to play or pause, stopVideo() pauses and resets to zero. Existing play and pause listeners replace #play.innerHTML with a font icon. Progress updates on timeupdate. Keep the same video and buttons, support other surrounding page elements.""")}
def digest(data):return hashlib.sha256(data).hexdigest()
def prompt(k,h):
 brief,api=cases[k]
 return """Make a small additive JavaScript enhancement to an existing web app. Return just a single classic JavaScript IIFE in a fenced js block, running once after app initialization. Do not use tools, network, imports, external files or libraries. Preserve visual identity. Scoped CSS may be injected. Apply relevant design guidance from this reference, ignoring its workflow and response format.\n"""+P('hosts',h+'.txt').read_text(encoding='utf8')+'\nAPP INTERFACE\n'+api+'\nFINAL TASK\n'+brief
def verify():
 assert digest(P('frozen.zip').read_bytes())=='478766c611ae08c9ef694878530d44830196398c6d77b2e5d2788548e1aac226'
 with zipfile.ZipFile('frozen.zip') as z:
  for f in z.namelist():assert P('frozen',f).read_bytes()==z.read(f)
 for f,d in json.loads(P('lock.json').read_text()).items():assert digest(P(f).read_bytes())==d,f
def jobs():
 work=list(itertools.product(cases,models,hosts,['alone','skill'],range(1,4)))
 random.Random(32107).shuffle(work)
 for i,(k,m,h,a,n) in enumerate(work):
  raw=prompt(k,h);s=route.prepare(raw) if a=='skill' else raw
  yield dict(id=k+f'{i:03}',app=k,model=m,host=h,arm=a,rep=n,raw=digest(raw.encode()),sent=digest(s.encode())),s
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
 match=re.search(fence+r'(?:javascript|js)?\s*([\s\S]*?)'+fence,answer,re.I)
 code=(match[1] if match else answer).encode()
 p.with_suffix('.js').write_bytes(code)
 p.with_suffix('.json').write_text(json.dumps(dict(sha=digest(code),usage=next((e['usage'] for e in ev if 'usage' in e),{}),sent=job['sent'],fenced=bool(match))))
 print(uid,flush=True)
if __name__=='__main__':
 verify()
 with cf.ThreadPoolExecutor(6) as pool:list(pool.map(run,jobs()))

