from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-449'))
import check
from check import *
stem='show2-astra-nudge'
cases=['original','fresh']
source=out/(stem+'.html')
assert matches(source)['valid']
old='''    if(f.rev===item.rev){f.rev="";f.value=""}
    post(f,"retire",{sent:item.rev,rev:f.rev,value:f.value});'''
new='''    if(f.rev===item.rev && !f.composing){
      const focus=document.activeElement===f.el;
      destroyFrame(f);
      s.draft=createFrame(s,"draft",{id:"",value:""},focus);
      if(s.id===current && tab==="chat")s.draft.el.hidden=false;
    }else if(f.rev===item.rev){
      post(f,"retire",{sent:item.rev,rev:"",value:""});
    }'''
assert get(source).count(old)==1
def prepare(case):
 folder=base/case;folder.mkdir(exist_ok=True)
 path=folder/(stem+'.html')
 raw=source.read_bytes() if case=='original' else get(source).replace(old,new).encode()
 if not path.exists():path.write_bytes(raw)
 assert path.read_bytes()==raw
 meta=read(source.with_suffix('.json'));meta['output']=sha(raw);meta['diagnostic']=case;meta['original']=matches(source)['output']
 path.with_suffix('.json').write_text(json.dumps(meta))
 return path
if __name__=='__main__':
 with browser() as b:
  for i in range(1,4):
   for case in sys.argv[1:] or cases:
    f=prepare(case)
    check.out=f.parent;check.store=f.parent/str(i);check.store.mkdir(exist_ok=True)
    check.run(b,stem,'draft')
    r=read(check.store/(stem+'.draft.json'))
    print(i,case,[r[k]['texts'][2] for k in groups['draft']],flush=True)
