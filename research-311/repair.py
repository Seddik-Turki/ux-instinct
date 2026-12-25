from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-303'))
from choices import *
name='show2-astra-nudge'
f=out/(name+'.html')
src=matches(f)['output']
assert src=='0d0fc89bde0c78de947d849af71a166f176fdc260e6aeede6cf4ca615654855a'
raw=get(f)
a='  const heads=rows.filter(r=>!used.has(r.id)&&!r.sent);'
assert raw.count(a)==1
fixed=raw.replace(a,a+"""
  // Keep the unsent alternative separate from the next message.
  const latest=rows.at(-1);
  if(latest?.sent)heads.push({id:latest.id,text:""});""")
if __name__=='__main__':
 dest=lab/'repaired.html'
 dest.write_text(fixed,encoding='utf8')
 dest.with_suffix('.json').write_text(json.dumps(dict(original=src,output=sha(dest.read_bytes()))))
 s=get(lab.parent/'research-300/compare.py').replace('research-297','research-303').replace('300','311')
 s=s[:s.index('for name,patch')]+"""for name,patch,model in [('show2-astra-nudge','repaired','GPT-6.3 Astra')]:
"""+s[s.index(' original='):]
 s=s.replace("for k,title in [('note','Back cover'),('chat','Message')]:","for k,title in [('chat','Send a second message')]:")
 s=s[:s.index('  task=')]+"""  task='Open Juniper. Choose Hazel 527 in the chat draft menu. Click Send. Immediately type Cotton 891 without clicking. Check the composer, then Send again. Compare the two transcripts. Can you still retrieve Birch 416 separately?'
"""+s[s.index('  rows.append'):]
 s=s.replace('Recover a draft','After Send').replace('Try recovering Hazel 527','Try sending two messages').replace('Same interface on both sides. One has a manual save fix. Hover over a draft number or focus it to check its label.', 'Same interface on both sides. One has a manual fix for what happens after Send.')
 Path('compare.py').write_text(s,encoding='utf8')

