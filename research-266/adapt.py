from pathlib import Path
def bind(src):
 key='setItem(k,v){m.set(String(k),String(v))}'
 assert src.count(key)==2 and src.index(key)<src.index('sessionStorage')
 src=src.replace(key,"setItem(k,v){m.set(String(k),String(v));host.postMessage({type:'write266',pairs:[...m]},'*')}",1)
 mark='const m=new Map(__SAVED__),host=window.parent;'
 assert src.count(mark)==1
 src=src.replace(mark,mark+"""
 addEventListener('message',e=>{
  if(e.source!==host||!['sync266','close266'].includes(e.data?.type))return;
  if(Array.isArray(e.data.pairs)){m.clear();for(const [k,v] of e.data.pairs)m.set(k,v)}
  if(e.data.type==='close266'){dispatchEvent(new Event('pagehide'));host.postMessage({type:'flushed266',pairs:[...m]},'*')}
 });""")
 assert src.count('renderAll();\npersist();')==1
 return src.replace('renderAll();\npersist();',"renderAll();\npersist();if(__START_CHAT_266__)switchTab('chat');")
def tabs(s):
 s=s.replace('function load(){',Path('bridge.js').read_text(encoding='utf8')+'\nfunction load(){')
 start=s.index(' s.append(f);requestAnimationFrame')
 end=s.index('\n }',start)
 return s[:start]+" $('panels').append(s);paired(s,f,src,button,labels[i]);"+s[end:]
