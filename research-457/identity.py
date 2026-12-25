from repeat_probe import *
def build():
 f=prepare('fresh')
 p=lab/'identity'/f.name;p.parent.mkdir(exist_ok=True)
 s=get(f)
 def patch(a,b):
  nonlocal s
  assert s.count(a)==1
  s=s.replace(a,b)
 patch('compositionend",()=>{','compositionend",event=>{')
 patch('let historyEpoch=0;', 'let historyEpoch=0, retired=null;')
 patch('if(composing){queuedSync={expected:rev,rev:m.rev,value:m.value};return}', 'if(composing){retired=m.sent;return}')
 patch('composing=false;report();send("composing",{active:false});','''composing=false;
    if(isDraft && retired && retired===rev){
      const text=!event.data && value()===last?"":value();
      const active=document.activeElement===root;
      const selection=[root.selectionStart,root.selectionEnd];
      retired=null;suppress=true;last=null;
      const host=root.parentNode,after=root.nextSibling;
      root.remove();host.insertBefore(root,after);root.value="";
      if(active)root.focus({preventScroll:true});
      if(active && text){try{document.execCommand("insertText",false,text)}catch(e){}}
      if(value()!==text)root.value=text;
      root.setSelectionRange(...selection);
      suppress=false;
    }
    report();send("composing",{active:false});''')
 if not p.exists():p.write_bytes(s.encode())
 assert p.read_bytes()==s.encode()
 meta=read(f.with_suffix('.json'));meta.update(output=sha(p.read_bytes()),diagnostic='local',original=sha(f.read_bytes()))
 p.with_suffix('.json').write_text(json.dumps(meta));return p
if __name__=='__main__':
 with browser() as b:
  for i in (1,2):
   for mode in ['repeat','cancel','commit']:run(b,build(),mode,i)

