"""English request router. No prompt storage, network call or model dependency."""
import sys,json,re,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
CORE='For interactive UI, honor explicit requirements and existing bindings first. Prefer native behavior. Verify the intended action and a conflicting context. Apply only relevant guidance.'
LIMIT=1900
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
 if has(r'(?:write|draft|update|create|generate|edit|add) (?:an? |the |some )?(?:docs?|documentation|unit tests?|blog|readme|article|tutorial|report|essay|email|release notes|summary|migration|sql|script|python|tests? for|copy for)|save (?:the |this )?(?:csv|json|xml) as',text):return False
 if has(r'sql|migration|database|server that|api endpoint|backend|spreadsheet analysis|log file|server logs?|csv file|cli command|shell script|parser|changelog|documentation|transcript',text) and not has(r'frontend|web ui|client.side|user interface|(?:build|implement|wire|fix|create) (?:an? |the )?(?:form|button|component|widget|page|screen)',text):return False
 return bool(has(r'rework|closes?|vanish(?:es)?|hangs?|stops? working|unexpected|break|build|implement|create|fix|wire|add|make|enable|repair|finish|improve|provide|support|keep|prevent|change|design|allow|display|show|render|update|let|restore|handle|copy|give|ensure|develop|need|want|audit|review|integrate|remove|replace|bug|broken|breaks?|los(?:e|es|t)|disappears?|unexpectedly|reappear\w*|fails?|cancel\w*|jump\w*|stuck|captures?|disappear|keeps|won.t|can.t|stop|flashes|freezes|blocks|resets?|instead|should|can.t|doesn.t|won.t|not working|does not|cannot|unable|twice|when i|on click|on submit|interactive|frontend|website|web app|ui',text))
def select(prompt,entries=None):
 text=re.split(r'(?im)^\s*(?:final task|user request)\s*:?\s*$',prompt)[-1]
 text=re.sub(chr(96)*3+r'[\s\S]*?'+chr(96)*3,' ',text)
 text=re.split(r'(?i)<!doctype|<main\b|<script\b|'+chr(96)*3,text,1)[0][:7000]
 text=' '.join(re.sub('<[^>]+>',' ',text).lower().replace('’',"'").split())
 if not intent(text):return [],''
 hits=[]
 for e in library() if entries is None else entries:
  ms=list(re.finditer(r'\b(?:'+e['pattern']+r')\b',text))
  if ms:hits.append((-len(ms),ms[0].start(),-len(ms[0][0]),e['id'],e['text']))
 if has('(?:edits? to|change) (?:the )?(?:colou?rs?|spacing|layout|typography)',text):hits=[x for x in hits if x[3]!='edits']
 if not hits and not has('interactive|web ui|frontend|web app|website|user interface',text):return [],''
 worklist=any(x[3]=='bulk' for x in hits)
 if worklist:
  hits.sort(key=lambda x:(x[3]!='bulk',x))
 body=CORE
 ids=[]
 for _,_,_,key,rule in (hits if worklist else sorted(hits))[:4]:
  if len(body)+1+len(rule)<=LIMIT:
   body+='\n'+rule
   ids.append(key)
 if worklist:
  note='Verify Back and Forward against the actual controls and rows. Offer recovery from no matches. Escape clears focused search outside composition. Preserve the host design and existing operations.'
  if len(body)+len(note)+1<=LIMIT:body+='\n'+note
 if worklist:
  guidance='\nUse existing route-specific types and typed updater arguments. Never widen validated enums to strings or spread a router-wide search union. Prefer established language features. Keep strict type checks clean. Fix state at its owner where allowed. Avoid global DOM observers. Test both the display and selection logic with a sidebar open, including narrow content widths.'
  if len(body)+len(guidance)<=LIMIT:body+=guidance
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
