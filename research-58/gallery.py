import json,re,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
out=root/'pilot'
# Offline harness. Apps remain in their own opaque origin, with a per-frame memory store.
shim="""<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data: blob:; font-src data:; form-action 'none'; base-uri 'none'"><script>
(()=>{const q=new Map();Object.defineProperty(navigator,'locks',{value:{request(key,...args){const fn=args.at(-1),r=(q.get(key)||Promise.resolve()).then(()=>fn({name:key,mode:'exclusive'}));q.set(key,r.catch(()=>{}));return r}}});const m=new Map();Object.defineProperty(window,'localStorage',{value:{getItem(k){return m.get(String(k))??null},setItem(k,v){m.set(String(k),String(v))},removeItem(k){m.delete(String(k))},key(i){return [...m.keys()][i]??null},get length(){return m.size},clear(){m.clear()}}});(()=>{let m=new Map();Object.defineProperty(window,'sessionStorage',{value:{getItem(k){return m.get(String(k))??null},setItem(k,v){m.set(String(k),String(v))},removeItem(k){m.delete(String(k))},key(i){return [...m.keys()][i]??null},get length(){return m.size},clear(){m.clear()}}})})()})();
</script>"""
def wrap(s):
 assert not re.search(r'\b(?:fetch|XMLHttpRequest|WebSocket|window\.open|importScripts|eval)\s*\(|\blocation(?:\.href)?\s*=|<iframe|<object|<embed|<script[^>]+src',s,re.I)
 return '<!doctype html>'+shim+re.sub(r'<!doctype[^>]*>','',s,flags=re.I)
