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
tasks={'dispatch': ('Cue', 'Search for “House opens at seven” and open the Sound occurrence. Go back. Schedule a post in Stage, switch rooms and try to cancel it from the scheduled list.'), 'museum': ('Cutaway', 'Choose Spindle in the tree. Orbit the stand and hide the selected part. Show it again and select Folded peak. Can you identify each from the scene alone?'), 'notes': ('Proof', 'Change the note body. Preview a snapshot, then cancel. Restore an older version, switch notebooks and check the identically titled note before returning.')}
def compile_gallery():
 records=[]
 for f in sorted(out.glob('*-skill.html')):
  stem=f.stem.removesuffix('-skill')
  name=stem.split('-')[0]
  if not (out/(stem+'-control.html')).exists():continue
  apps=[]
  for arm in ['control','skill']:
   src=out/(stem+'-'+arm+'.html')
   meta=json.loads(src.with_suffix('.json').read_text())
   assert meta['output']==hashlib.sha256(src.read_bytes()).hexdigest()
   apps.append(wrap(src.read_text(encoding='utf8')))
  records.append(dict(id=stem,label=tasks[name][0]+' · '+str(len(records)+1),model=meta['model'],task=tasks[name][1],apps=apps))
 assert records
 s=(root/'gallery.template.html').read_text(encoding='utf8').replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c'))
 (root/'Model-AB.html').write_text(s,encoding='utf8')
 print([r['id'] for r in records])
if __name__=='__main__':compile_gallery()
