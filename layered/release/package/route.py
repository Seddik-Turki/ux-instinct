"""Local deterministic prompt routing. No prompt storage or network access."""
import sys,json,re,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
CORE='Interactive UI only. Respect requirements, existing bindings and component defaults. Check intended actions and conflicting contexts. Use synthetic data for verification.'
LIMIT=740
def library():
 return json.loads((HERE/'library.json').read_text(encoding='utf8'))
def select(prompt,entries=None):
 entries=library() if entries is None else entries
 # A final task section takes precedence over reference material.
 text=re.split(r'(?im)^\s*(?:final task|user request)\s*:?\s*$',prompt)[-1]
 text=re.split(r'(?i)<!doctype|<main\b|<script\b|'+chr(96)*3,text,1)[0][:6000].lower()
 if re.search(r'\b(noninteractive|static (page|brand|content|site)|css.only|styling only|backend.only|api.only|translate|proofread|change only the color)\b',text):return [],''
 # Ignore writing, explanation, styling and service work with incidental UI terms.
 if re.search(r'\b(?:explain|write (?:an? )?(?:blog|post|article|essay|unit tests?)|colou?r only|api endpoint|sql index|database|server that|save (?:this |the )?(?:csv|json|xml) as)\b',text) and not re.search(r'\b(?:frontend|web ui|client.side|user interface)\b',text):return [],''
 hits=[]
 for e in entries:
  matches=list(re.finditer(r'\b(?:'+e['pattern']+r')\b',text))
  if matches:hits.append((-len(matches),matches[0].start(),e['id'],e['text']))
 if not hits and not re.search(r'\b(interactive|web ui|frontend|web app|website|user interface)\b',text):return [],''
 ids=[];body=CORE
 top=sorted(hits)[:3]
 if len(CORE)+sum(1+len(x[3]) for x in top)>LIMIT:
  briefs={e['id']:e['short'] for e in entries}
  hits=[(a,b,k,briefs[k]) for a,b,k,_ in top]
 for _,_,key,rule in sorted(hits):
  if len(ids)>=3:break
  if len(body)+len(rule)+1<=LIMIT:
   ids.append(key);body+='\n'+rule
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
