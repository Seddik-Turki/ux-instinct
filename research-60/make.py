from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source=(root.parent/'research-59/fresh.py').read_text(encoding='utf8')
guard=source[source.index('thread=os.'):source.index('tasks=json')]
gen=source.replace("root/'newtasks.json'","root.parent/'research-59/newtasks.json'").replace('gpt-6.2-astra','gpt-6.1-sol').replace('fresh-response','held-response').replace('fresh.json','held.json').replace("root/'release/package/route.py'","root/'map.txt'").replace("7d28755748e1b765190cc9de7b344d6ecd4d66bb25fa2dbb9b639616e229bc96",sha(root/'map.txt')).split('import measure')[0]
def put(f,s):
 p=root/f
 if p.exists():assert p.read_text(encoding='utf8')==s
 else:p.write_text(s,encoding='utf8')
put('held.py',gen)
put('guard.py','import os,sys\nfrom pathlib import Path\n'+guard)
files=['map.txt','protocol.md','classify.py','held.py','guard.py']
put('freeze.json',json.dumps({k:sha(root/k) for k in files},indent=2))
