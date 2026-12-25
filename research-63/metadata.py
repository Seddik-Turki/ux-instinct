from discover import *
from collections import Counter
short='Add intuitive behavior after the design is in place'
with zipfile.ZipFile(archive) as z:long=z.read('ux-instinct/SKILL.md').decode().split('description: ')[1].splitlines()[0]
words=lambda s:re.findall(r'[a-z]+',s.lower())
def probe(m):
 dest=root/('meta-'+m.split('-')[-1]+'.json')
 if dest.exists():return
 with tempfile.TemporaryDirectory(prefix='probe-') as td:
  p=Path(td)
  setup(p)
  msg='From your available skills metadata, quote only the description shown for ux-instinct. Omit paths. Reply ABSENT if unavailable. No tools.'
  answer,info=ask(p,msg,m)
  for key,value in [('short',short),('long',long)]:
   info[key]=dict(exact=value.lower() in answer.lower(),matching=sum((Counter(words(value))&Counter(words(answer))).values()),outOf=len(words(value)))
  info['absent']='absent' in answer.lower()
  info['answerWords']=len(words(answer))
  dest.write_text(json.dumps(info,indent=2))
  print(m,info,flush=True)
for m in ('gpt-6.1-sol','gpt-6.2-astra'):probe(m)
