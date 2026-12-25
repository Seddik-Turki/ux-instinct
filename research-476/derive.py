from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-475'))
from common import *
n='show1-astra-nudge'
src=out/(n+'.html')
def patch(s):
 a="const area=document.getElementById('text')"
 b="area.value='';area.value=value;"
 start="area.addEventListener('input',"
 end="window.addEventListener('pagehide',"
 send="if(send)send.addEventListener('click',sendMessage);"
 assert all(s.count(k)==1 for k in [a,b,start,send])
 s=s.replace(a,"let area=document.getElementById('text')").replace(b,"""if(config?.chat && !composing && area.value!==value){
   const fresh=area.cloneNode(false);
   fresh.value=value;
   area.replaceWith(fresh);
   area=fresh;
   bindField();
  }else{area.value='';area.value=value;}""")
 i=s.index(start);j=s.index(end,i)
 return s[:i]+"function bindField(){\n"+s[i:j].replace(send,'')+"}\nbindField();\n"+send+"\n"+s[j:]
if __name__=='__main__':
 for name,data in [('original',src.read_bytes()),('rebind',patch(get(src)).encode())]:
  dest=lab/name;dest.mkdir(exist_ok=True)
  f=dest/src.name
  meta=matches(src);meta.update(parent=meta['output'],output=sha(data),variant=name)
  f.write_bytes(data);f.with_suffix('.json').write_text(json.dumps(meta))
  print(name,meta['output'])
