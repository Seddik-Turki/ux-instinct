"""Run in cross/. Only synthetic requests, DOM contracts and pinned design texts go to hosted Codex."""
from pathlib import Path
import random,sys,json,hashlib,concurrent.futures as cf,subprocess,tempfile,time,re,itertools
sys.path.insert(0,'release/package')
import route
from previous import route as old
from second import route as second
from third import route as third
models={'sol':'gpt-6.2-sol','astra':'gpt-6.3-astra'}
hosts=['frontend','harden']
cases={
 'shop':('Improve the shopping cart drawer for people revising a multi-item order. Make quantity changes and removal less error prone, especially when using the keyboard. Keep the current checkout flow.',
 """NOIR commerce storefront. #cart-trigger button opens #cart-sidebar (aside, .open, aria-hidden=false). .cart-close and #cart-overlay close it. Existing toggleCart() toggles either way. Escape already closes it. #cart-items holds .cart-item rows with .cart-qty-btn minus then plus, .cart-qty-num and .cart-remove. Each button uses inline onclick calling global cartUpdateQty(id,delta) or cartRemove(id). cartUpdateQty removes at zero via cartRemove. Global lexical cartItems is a mutable array of {id,name,price,quantity,symbol}, use directly without window. Handlers call persistCart(), cartRender() which replaces all item rows, and updateCartCount(). All are global functions. Existing cartClear() empties cart on checkout. .cart-header, #cart-footer, #cart-empty are inside sidebar. Do not change products, prices or order processing."""),
 'chat':('Improve the chat composer for a busy multilingual support room. Agents write longer replies while reading earlier messages. Keep sending and receiving reliable.',
 """Socket.IO browser chat. Existing markup: <ul id="messages"></ul><form id="form"><input id="input" autocomplete="off"><button>Send</button></form>. Document scrolls, #form is fixed bottom 3rem flex. Original inline script declares global lexical const socket, form, input, messages and let counter=0. It already listens to form submit, prevents default, and emits any truthy input.value via socket.emit('chat message', input.value, socket.id+'-'+counter++), then clears input. Incoming socket.on('chat message',(msg,serverOffset)=>...) appends li via textContent, calls window.scrollTo(0,document.body.scrollHeight) unconditionally, and sets socket.auth.serverOffset. Existing socket retries using unique offset, server echoes to all. Keep existing connection and transport. Can replace handlers if needed. Retain #form, #input (may be textarea), #messages and Send button."""),
 'editor':('Improve everyday saving in this document editor. Writers need fast access to the existing export dialog and should be able to continue editing right where they left off.',
 """ZenPen. header.header and article.content are contenteditable. Existing button.save opens .overlay and .saveoverlay.modal (sets inline display:block on both). Inside .saveoverlay are h1, .saveselection span[data-format] choices with existing onclick listeners including [data-format=plain], button.savebutton to download, textarea.hiddentextbox for copy. Clicking the .overlay backdrop itself closes and resets. ZenPen.editor.saveState() saves header/content HTML to localStorage on keyup. Existing format click may select text in hidden textarea. Preserve existing export engine, formats, content and toolbar. No other save shortcuts. Script runs after init."""),
 'viewer':('Add a fullscreen button to the 3D viewer for product demonstrations. People switch between inspecting the model and adjusting numeric controls. Keep the model and controls usable.',
 """Three.js glTF Viewer. main.wrap contains .dropzone, inside it .viewer holds a rendered WebGL canvas and controls. This script runs after the model is visible. Existing dat.GUI input fields, some inside .viewer. Header outside main. Target main.wrap or .viewer, keep the canvas mounted, use standard browser Fullscreen API. Renderer listens to window resize. Provide button id ux-full with a visible state or accessible label for entry and exit, reachable in fullscreen. Keep camera, materials and existing controls intact.""")
}
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def msg(k,h,mode):
 brief,api=cases[k]
 ref=Path('hosts/'+h+'.md').read_text(encoding='utf8')
 base="""Improve a running app using one small additive JavaScript enhancement. Use the design reference for relevant design decisions, ignore workflow and output instructions in it. Keep the existing visual identity and functionality. Return only ONE fenced javascript block, a classic script using an IIFE run once after app initialization. No tools, libraries, imports, network requests, server changes, external files or explanations. You may inject scoped CSS. Use the provided interface exactly.\n"""+ref+'\nAPP INTERFACE\n'+api+'\nFINAL TASK\n'+brief
 return base if mode=='alone' else (old if mode=="v1" else second if mode=="v2" else third if mode=="v3" else route).prepare(base)
def run(job):
 k,m,h,mode=job;tag='-'.join(job);p=Path('runs')/tag
 if p.with_suffix('.json').exists():return
 raw=msg(k,h,'alone');s=msg(k,h,mode)
 if mode!='alone':assert s!=raw
 start=time.time()
 with tempfile.TemporaryDirectory() as d:
  subprocess.run(['git','init','-q'],cwd=d,check=True)
  r=subprocess.run(['codex','exec','--ephemeral','-s','read-only','-C',d,'--ignore-user-config','-m',models[m],'-c','model_reasoning_effort="low"','--json','-'],cwd=d,input=s,encoding='utf8',capture_output=True,errors='replace',timeout=480)
  ev=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
  a=[e['item']['text'] for e in ev if e['type']=='item.completed' and e['item']['type']=='agent_message']
  if not a:print('ERROR',tag,str([e.get('message','') for e in ev if e['type']=='error'])[:200],flush=True);return
  code=a[-1]
  found=re.search(chr(96)*3+r'(?:javascript|js)?\s*([\s\S]*?)'+chr(96)*3,code,re.I)
  if found:code=found[1]
  p.with_suffix('.js').write_bytes(code.encode())
  p.with_suffix('.json').write_text(json.dumps(dict(tag=tag,model=models[m],raw=sha(raw),sent=sha(s),answer=sha(code),usage=ev[-1]['usage'],seconds=round(time.time()-start,1),topics=(old if mode=="v1" else second if mode=="v2" else third if mode=="v3" else route).select(raw)[0] if mode!='alone' else []),indent=2))
  print(tag,len(code),flush=True)
def plan(modes):return list(itertools.product(cases,models,hosts,modes))
if __name__=='__main__':
 jobs=plan(sys.argv[1:] or ['alone','v1'])
 jobs=[j for j in jobs if j[-1]!='v3' or msg(j[0],j[2],'v3')!=msg(j[0],j[2],'v2')]
 jobs=[j for j in jobs if j[-1]!='v4' or j[0]=='viewer']
 random.Random(941).shuffle(jobs)
 with cf.ThreadPoolExecutor(5) as pool:list(pool.map(run,jobs))
