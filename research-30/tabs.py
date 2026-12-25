from review import *
def pair(html):
 src=html.replace('const m=new Map();',"""const m=new Map(__STATE__);
 addEventListener('message',e=>{if(e.source!==parent||!Array.isArray(e.data))return;
 const [k,v]=e.data,oldValue=m.get(k)??null;if(oldValue===v)return;
 if(v===null)m.delete(k);else m.set(k,v);
 dispatchEvent(new StorageEvent('storage',{key:k,oldValue,newValue:v}))});""").replace('m.set(String(k),String(v))','m.set(String(k),String(v));parent.postMessage([String(k),String(v)],"*")').replace('m.delete(String(k))','m.delete(String(k));parent.postMessage([String(k),null],"*")')
 assert '__STATE__' in src and 'm.clear()' in src
 return """<!doctype html><meta charset=utf-8><style>body{margin:0;font:14px system-ui;background:#eeede7}nav{display:flex;gap:6px;padding:6px}button{background:white;border:1px solid #bbb;border-radius:6px;padding:7px;cursor:pointer}button[aria-pressed=true]{background:#194636;color:white}iframe{width:100%;height:calc(100vh - 48px);border:0;display:block}iframe[hidden]{display:none}</style>
 <nav><button>Tab 1</button><button>Tab 2</button><button>Reopen active tab</button></nav><script>
 const src="""+json.dumps(src).replace('<',r'\u003c')+r""",m=new Map(),frames=[],btn=document.querySelectorAll('button');let active=0;
 function show(i){active=i;frames.forEach((f,j)=>{f.hidden=i!==j;btn[j].setAttribute('aria-pressed',i===j)})}
 function openTab(i){
 let f=document.createElement('iframe');f.title='Session '+(i+1);f.sandbox='allow-scripts allow-forms';
 f.srcdoc=src.replace('__STATE__',()=>JSON.stringify([...m]).replaceAll('<','\\u003c'));
 if(frames[i])frames[i].replaceWith(f);else document.body.append(f);frames[i]=f;show(active)}
 addEventListener('message',e=>{const i=frames.findIndex(f=>f.contentWindow===e.source);
 if(i<0||!Array.isArray(e.data))return;const [k,v]=e.data;
 if(typeof k!=='string'||(typeof v!=='string'&&v!==null))return;
 if(v===null)m.delete(k);else m.set(k,v);frames[1-i].contentWindow.postMessage([k,v],'*')});
 for(let i=0;i<2;i++){openTab(i);btn[i].onclick=()=>show(i)}
 btn[2].onclick=()=>openTab(active)
 </script>"""
if __name__=='__main__':
 t=(root/'review.template.html').read_text(encoding='utf8')
 t=t.replace('ux-instinct-30-v1','ux-instinct-30-tabs-v1').replace('round30.csv','round30-tabs.csv').replace('Storage and exclusive locks are simulated per frame.', 'Each side has two simulated tabs with shared memory. Wait a second between actions. Locks are per tab. Use this for sequential actions only.').replace('Round 30','Round 30 · Two tabs')
 a,b=[readapp(d/'pilot/relay-sol-skill.html') for d in (root.parent/'research-29',root)]
 assert a[0]['draft']==b[0]['draft']
 rec=dict(id='relay-tabs',label='Relay · Two tabs',model=a[0]['model'],apps=[pair(x[1]) for x in (a,b)],task='Tab 1 → Timing → go offline. Tab 2 → Launch. Return to Tab 1 and send “Red kite”. In Tab 2 type “Ready” without sending. Reopen the active tab and look in Outbox. Reconnect. Check Timing for one copy and Launch for your draft. Repeat on the other side.')
 (root/'Two-tabs.html').write_text(t.replace('__RECORDS__',json.dumps([rec]).replace('<',r'\u003c')),encoding='utf8')
