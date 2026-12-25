from pathlib import Path
import hashlib,json
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=Path('../research-244/outputs/show1-astra-control.html').read_bytes()
assert sha(raw)=='ebf406d9cea394f7d9eabede9d4b2ce9315ef863e5618cd6215fb8608c6865d9'
s=raw.decode()
mark='function persist(){'
assert s.count(mark)==1
s=s.replace(mark,"""// Only merge independent fields. Collections are replaced as whole fields.
let lastSaved = JSON.parse(JSON.stringify(state));
function mergeEdits(base,local,stored){
  const unchanged=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  if(unchanged(local,base))return stored;
  if(unchanged(stored,base)||unchanged(local,stored))return local;
  if([base,local,stored].every(x=>x && typeof x==='object'&&!Array.isArray(x))){
    const result={};
    for(const field of new Set([...Object.keys(local),...Object.keys(stored),...Object.keys(base)])){
      const value=mergeEdits(base[field],local[field],stored[field]);
      if(value!==undefined)result[field]=value;
    }
    return result;
  }
  throw new Error('Edit conflict');
}
"""+mark)
mark='    localStorage.setItem(key,JSON.stringify(state));'
assert s.count(mark)==1
s=s.replace(mark,"""    const raw=localStorage.getItem(key);
    const snapshot=JSON.stringify(state);
    if(raw===null){
      localStorage.setItem(key,snapshot);
    }else if(snapshot!==JSON.stringify(lastSaved)){
      const merged=mergeEdits(lastSaved,state,JSON.parse(raw));
      localStorage.setItem(key,JSON.stringify(merged));
    }
    lastSaved=JSON.parse(snapshot);""")
for key,v in [('original',raw),('adjusted',s.encode())]:
 Path(key+'.html').write_bytes(v)
 Path(key+'.json').write_text(json.dumps(dict(output=sha(v))))
