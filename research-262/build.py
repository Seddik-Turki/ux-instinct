from pathlib import Path
import json,hashlib
sha=lambda d:hashlib.sha256(d).hexdigest()
src=Path('../research-257/outputs/show1-astra-nudge.html')
raw=src.read_bytes()
assert sha(raw)=='641ef96ffe68d0c9448c7c16efcca10d41c0af33b3b05095087b92d1eb3c9a52'
s=raw.decode()
for old,new in [
 ('if(i>=0) selected=i;','if(i>=0){ selected=i; canvas.focus({preventScroll:true}); }'),
 ('if(drag || e.target!==canvas) return;',"""const rowIndex=items.findIndex(item=>item.card.querySelector('.object-button')===e.target);
  if(drag || (e.target!==canvas && rowIndex<0)) return;"""),
 ('if(directions[e.key]){',"""if(directions[e.key]&&!e.altKey&&!e.metaKey&&!e.ctrlKey){
    if(rowIndex>=0)selected=rowIndex;""")]:
 assert s.count(old)==1,old
 s=s.replace(old,new)
for key,v in [('original',raw),('adjusted',s.encode())]:
 Path(key+'.html').write_bytes(v)
 Path(key+'.json').write_text(json.dumps(dict(output=sha(v))))
