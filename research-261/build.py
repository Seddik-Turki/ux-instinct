from pathlib import Path
import hashlib,json
src=Path('../research-257/outputs/show1-astra-control.html')
sha=lambda v:hashlib.sha256(v).hexdigest()
s=src.read_bytes()
assert sha(s)=='206ed8607422be019f04f3dc3090906760126ec3b8abc2035abf394a5b4cb3c3'
assert s.count(b'uniform int uMode;')==2
for key,v in [('original',s),('repaired',s.replace(b'uniform int uMode;',b'uniform mediump int uMode;'))]:
 Path(key+'.html').write_bytes(v)
 Path(key+'.json').write_text(json.dumps(dict(output=sha(v))))
