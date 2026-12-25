"""Construct an offline paired-tab replay for each revision."""
from gallery import *
bridge="""<script>
(()=>{
const store=new Map(),api={getItem:k=>store.get(String(k))??null,setItem(k,v){
 k=String(k);v=String(v);if(store.get(k)===v)return;
 store.set(k,v);parent.postMessage({kind:'write',k,v},'*')
},key:i=>[...store.keys()][i]??null,get length(){return store.size}};
Object.defineProperty(window,'localStorage',{value:api});
addEventListener('message',e=>{
 if(e.source!==parent||e.data?.kind!=='sync')return;
 const {k,v}=e.data,oldValue=api.getItem(k);if(v===oldValue)return;
 store.set(k,v);
 dispatchEvent(new StorageEvent('storage',{key:k,oldValue,newValue:v,url:'about:srcdoc'}))
});
addEventListener('load',()=>{const first=document.querySelector('.entry button');if(first)first.click()})
})();
</script>"""
apps=[]
for arm in ['control','skill']:
 f=out/('resume-sol-'+arm+'.html')
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
 src=wrap(f.read_text(encoding='utf8'))
 apps.append(re.sub(r'<script>.*?</script>',lambda m:bridge,src,count=1,flags=re.S))
html=(root/'twins.template.html').read_text(encoding='utf8').replace('__APPS__',json.dumps(apps).replace('<',r'\u003c'))
(root/'Two-tabs.html').write_text(html,encoding='utf8')
