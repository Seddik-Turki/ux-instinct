from common import *
def preview(f):
 raw=get(f)
 if f.stem=='show1-sol-nudge':
  assert matches(f)['output']==read(root/'preview-hashes.json')[f.stem]
  # Preserve separate editor histories inside opaque previews. Use the app's
  # own store in each editor, with per-side storage replication.
  raw=raw.replace('const config = JSON.stringify({chat, token});',r"""const config = JSON.stringify({chat, token, id, field, walk:walks[id]}).replaceAll('<','\\u003c');""")
  raw=raw.replace("<script>(' + editor.toString()", "<script>' + makeStore.toString() + ';(' + editor.toString()")
  a='const call = (op, detail = {}) => parent.tidelineBridge(self, config.token, op, detail);'
  assert a in raw
  raw=raw.replace(a,"""const store=makeStore(window.localStorage,{[config.id]:config.walk});
  const call=(action,detail={})=>{
    const {id,field}=config;
    if(action==='id')return store.uid();
    if(action==='read')return store.read(id,field);
    if(action==='save')return store.save(id,field,detail);
    if(action==='choose')return store.choose(id,field,detail);
    if(action==='enqueue'&&field==='chat'){
      const record=store.enqueue(id,detail);
      send({type:'preview-queued',token:config.token},target);
      return {record,offline:store.offline()};
    }
    throw new Error('Unknown operation');
  };""")
  raw=raw.replace('  function addEditor(mount, id, field) {',"""  addEventListener('message',e=>{
    if(e.data?.type==='preview-queued'&&frames.some(f=>f.element.contentWindow===e.source&&f.token===e.data.token)){
      renderMessages();schedule();
    }
  });
  function addEditor(mount, id, field) {""")
 if f.stem=='show1-astra-nudge':
  assert matches(f)['output']==read(root/'preview-hashes.json')[f.stem]
  raw=raw.replace('if(parent.origin!==self.origin)return;', '').replace('const m=parent.make(key);','const m=model(localStorage,key,initial);').replace('function editor(key,chat){','function editor(key,chat,initial){')
  raw=raw.replace('<script>(${editor.toString()})(${JSON.stringify(key)},${chat});',r"""<script>${model.toString()};(${editor.toString()})(${JSON.stringify(key)},${chat},${JSON.stringify(chat?'':w.brief).replaceAll('<','\\u003c')});""")
 if f.stem=='show2-astra-nudge':
  assert matches(f)['output']==read(root/'preview-hashes.json')[f.stem]
  raw=raw.replace('const storage=parent.tidelineStore;', 'const storage=window.localStorage;')
 s=render(raw)
 if 'srcdoc' not in raw:return s
 anchor='setItem(k,v){m.set(String(k),String(v))}'
 assert anchor in s
 s=s.replace(anchor,"setItem(k,v){m.set(String(k),String(v));window.dispatchEvent(new CustomEvent('preview-parent-write',{detail:[String(k),String(v)]}))}",1)
 return s.replace('</script>',get(root/'child-storage.js')+'</script>',1)
