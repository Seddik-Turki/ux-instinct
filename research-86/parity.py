from pathlib import Path
import json,importlib.util
root=Path.cwd()
read=lambda p:json.loads(p.read_text(encoding='utf8'))
prompt=lambda _:Path('../research-84/brief.txt').read_text(encoding='utf8').strip()
stage=root/'release/package'
src=Path('../research-84/patch.py').read_text()
exec(src[src.index('def module'):src.index('print(total')].replace('total=0','total=0\nshort=0').replace('  total+=1','  assert old.deferred(q)==new.deferred(q)\n  short+=new.guidance(q,True)!=new.deferred(q)\n  total+=1'))
print(total,'unchanged,',short,'shortened in optional mode')
