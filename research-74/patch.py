from probe import *
f=here/'rollback.html'
src=get(files['sol'])
for a,b in [('return;finish();pointers.delete(e.pointerId)',"return;finish(e.type!=='pointerup');pointers.delete(e.pointerId)"),("('blur',()=>{finish();pointers.clear()})","('blur',()=>{finish(true);pointers.clear()})")]:
 assert src.count(a)==1
 src=src.replace(a,b)
f.write_bytes(src.encode())
f.with_suffix('.json').write_text(json.dumps(dict(output=sha(f.read_bytes()),manual=True)))
if __name__=='__main__':run({'rollback':f})

