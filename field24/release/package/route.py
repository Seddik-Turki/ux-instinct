"""English request router. No prompt storage, network call or model dependency."""
import sys,json,re,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
CORE='For interactive UI, honor explicit requirements and existing bindings first. Prefer native behavior. Verify the intended action and a conflicting context. Apply only relevant guidance.'
LIMIT=1450
def library():
 return json.loads((HERE/'library.json').read_text(encoding='utf8'))
def has(pattern,text):return re.search(r'\b(?:'+pattern+r')\b',text)
def intent(text):
 if has(r'(?:unused imports?|test double|alternative names|typos?|tracing for|telemetry for|dependency versions?|generate fixtures|mock server|lint errors?)',text) and not has(r'and (?:build|wire|implement|fix)',text):return False
 text=re.sub(r'\b(?:no|without|avoid) (?:any )?(?:backend|server|database|api) changes?\b|\b(?:do not|don.t) (?:change|touch|modify) (?:the )?(?:backend|database|server|api)\b',' ',text)
 # Filter the requested work, not every mention of a service or a file.
 if has(r'noninteractive|static (?:page|site|brand|content|landing)|css.only|styl(?:e|ing) only|colou?r only|change only the colou?r|backend.only|api.only|without changing behavio[u]?r',text):return False
 if has(r'(?:review|revise|improve|change) (?:the )?(?:wording|microcopy|copy)|design critique|(?:analytics|logging|telemetry) (?:for|to)|(?:csv|data) export|(?:a |the )?(?:flaky |unit |integration |snapshot )?tests? (?:for|suite)|(?:to|in) (?:postgres|mysql)|(?:a |the )?spreadsheet (?:of|for)|(?:in|on) the server|python class|a11y report',text) and not has('frontend|web ui|client.side|button|interactive',text):return False
 if re.match(r'^(?:please |can you |could you )*(?:summari[sz]e|translate|proofread|calculate|explain|describe|document|compare|classify|analyse|analyze|extract|rewrite|rename|review the wording|how do i|how can i|what (?:does|is|are)|why is)\b',text) and not has(r'(?:then |and )(?:build|fix|implement|wire|add|repair)',text):return False
 if has(r'(?:write|draft|update|create|generate|edit|add) (?:an? |the |some )?(?:docs?|documentation|unit tests?|blog|readme|article|tutorial|report|essay|email(?! composer\b)|release notes|summary|migration|sql|script|python|tests? for|copy for)|save (?:the |this )?(?:csv|json|xml) as',text):return False
 if has(r'sql|migration|database|server that|api endpoint|backend|spreadsheet analysis|log file|server logs?|csv file|cli command|shell script|parser|changelog|documentation|transcript',text) and not has(r'frontend|web ui|client.side|user interface|(?:build|implement|wire|fix|create) (?:an? |the )?(?:form|button|component|widget|page|screen)',text):return False
 return bool(has(r'delete|archive|rework|closes?|vanish(?:es)?|hangs?|stops? working|unexpected|break|build|implement|create|fix|wire|add|make|enable|repair|finish|improve|provide|support|keep|prevent|change|design|allow|display|show|render|update|let|restore|handle|copy|give|ensure|develop|need|want|audit|review|integrate|remove|replace|bug|broken|breaks?|los(?:e|es|t)|disappears?|unexpectedly|reappear\w*|fails?|cancel\w*|jump\w*|stuck|captures?|disappear|keeps|won.t|can.t|stop|flashes|freezes|blocks|resets?|instead|should|can.t|doesn.t|won.t|not working|does not|cannot|unable|twice|when i|on click|on submit|interactive|frontend|website|web app|ui',text))
def select(prompt,entries=None):
 text=re.split(r'(?im)^\s*(?:final task|user request)\s*:?\s*$',prompt)[-1]
 text=re.sub(chr(96)*3+r'[\s\S]*?'+chr(96)*3,' ',text)
 text=re.split(r'(?i)<!doctype|<main\b|<script\b|'+chr(96)*3,text,1)[0][:7000]
 text=' '.join(re.sub('<[^>]+>',' ',text).lower().replace('â€™',"'").split())
 if not intent(text):return [],''
 hits=[]
 catalog=library() if entries is None else list(entries)
 for e in catalog:
  ms=list(re.finditer(r'\b(?:'+e['pattern']+r')\b',text))
  if ms:hits.append((-len(ms),ms[0].start(),-len(ms[0][0]),e['id'],e['text']))
 # Infer related behaviors only in the relevant domain, after intent filtering.
 indexed={e['id']:e for e in catalog}
 def include(key):
  if key in indexed and not any(h[3]==key for h in hits):
   hits.append((-1,len(text),0,key,indexed[key]['text']))
 if has(r'cart|basket|checkout',text) and has(r'removals?|deletions?|(?:remove|delete) (?:actions?|controls?|buttons?)|(?:remove|delete) (?:an? |the )?(?:items?|products?|lines?|entries)|decrement|quantity (?:changes?|controls?|updates?|adjustments?)|change quantities|edit quantities|adjust quantities',text):
  if not has(r'(?:remove|delete) (?:the )?(?:cart|basket|checkout) (?:icon|badge|link|button)|(?:no|without|disable) (?:item )?removal',text):
   include('checkout')
   include('undo')
 if has(r'(?:batch|bulk) processing',text) and not has(r'selected (?:rows?|orders?|tickets?|items?|records?)|bulk (?:actions?|changes?|updates?)',text):
  if has(r'(?:overnight|scheduled|background) jobs?|processing (?:status|logs?|monitor|progress|history)|pipeline',text):
   hits=[x for x in hits if x[3]!='bulk']
 if has(r'(?:no|without|disable|omit|exclude) (?:an? )?undo',text):
  hits=[x for x in hits if x[3]!='undo']
 if has(r'(?:no|without|disable|omit|exclude) (?:any )?(?:bulk|batch|mass) ',text):
  hits=[x for x in hits if x[3]!='bulk']
 if has('(?:edits? to|change) (?:the )?(?:colou?rs?|spacing|layout|typography)',text):hits=[x for x in hits if x[3]!='edits']
 if not hits and not has('interactive|web ui|frontend|web app|website|user interface',text):return [],''
 worklist=any(x[3]=='bulk' for x in hits)
 priority={'bulk':0,'undo':1,'checkout':2,'navigation':3}
 if worklist or any(x[3]=='undo' for x in hits):
  hits.sort(key=lambda x:(priority.get(x[3],4),x))
 else:hits.sort()
 # Fill spare space after interaction rules and any bulk note.
 principles={e['id'] for e in catalog if e.get('layer')=='principle'}
 extra=[x for x in hits if x[3] in principles]
 hits=[x for x in hits if x[3] not in principles]
 body=CORE
 ids=[]
 for _,_,_,key,rule in hits:
  if len(ids)==4:break
  if len(body)+1+len(rule)<=LIMIT:
   body+='\n'+rule
   ids.append(key)
 if worklist:
  note='Check Back and Forward with real rows. Offer recovery from no matches. Escape clears focused search outside composition.'
  if len(body)+len(note)+1<=LIMIT:body+='\n'+note
 for _,_,_,key,rule in extra:
  if len(ids)>=4:break
  if len(body)+len(rule)+1<=LIMIT:
   body+='\n'+rule
   ids.append(key)
 # Spend spare space on camera behavior only for interactive 3D.
 if 'media' in ids and has(r'3[- ]?d|webgl|three\.js|orbit controls|model viewer',text):
  note='For 3D inspection provide orbit, bounded zoom and pan that moves the pivot. Store an immutable initial view per object. Reset camera, target, orientation, zoom, projection and inertia together, preserving model edits. Capture the active pointer. Clear drag on up, cancel, lost capture or blur. Ignore stray moves. Support touch and buttons. Recompute aspect and drawing buffer at resize and fullscreen.'
  if len(body)+1+len(note)<=LIMIT:body+=chr(10)+note
 # Keep optional details from crowding out other primary actions.
 for key in ids:
  note=indexed[key].get('extra','')
  if note and len(body)+len(note)+1<=LIMIT:body+=chr(10)+note
 return ids,body

def hook(msg):
 _,text=select(msg)
 return {'hookSpecificOutput':{'hookEventName':'UserPromptSubmit','additionalContext':text}} if text else {}
def prepare(msg):
 extra=hook(msg).get('hookSpecificOutput',{}).get('additionalContext','')
 return (extra+'\n\n' if extra else '')+msg
if __name__=='__main__':
 mode=sys.argv[1] if len(sys.argv)>1 else 'hook'
 if mode=='hook':
  payload=json.load(sys.stdin)
  out=hook(payload.get('prompt',''))
  if out:print(json.dumps(out))
 elif mode=='preview':
  print(json.dumps(select(sys.stdin.read()),ensure_ascii=True))
 elif mode=='exec':
  import shutil
  msg=sys.stdin.read()
  if not msg.strip():raise SystemExit('Pass a request on stdin')
  raise SystemExit(subprocess.run([shutil.which('codex') or 'codex','exec',*sys.argv[2:],'-'],input=prepare(msg),encoding='utf8').returncode)
 else:raise SystemExit('Choose hook, preview or exec')
