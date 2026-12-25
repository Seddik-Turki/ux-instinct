from probe_ime import *
def build():
 f=prepare('fresh')
 p=lab/'focused'/f.name;p.parent.mkdir(exist_ok=True)
 s=get(f)
 def patch(a,b):
  nonlocal s
  assert s.count(a)==1
  s=s.replace(a,b)
 patch('post(f,"retire",{sent:item.rev,rev:"",value:""});','f.retireAfterComposition=item.rev;')
 patch('f.composing=!!m.active;', '''f.composing=!!m.active;
    if(!f.composing && f.retireAfterComposition && field==="draft"){
      const focus=document.activeElement===f.el && s.id===current && tab==="chat";
      const keep=f.rev!==f.retireAfterComposition;
      const record=keep?{id:f.rev,value:f.value}:{id:"",value:""};
      destroyFrame(f);
      s.draft=createFrame(s,"draft",record,focus);
      s.draft.restoreCommit=keep && focus;
      if(s.id===current && tab==="chat")s.draft.el.hidden=false;
      if(focus)s.draft.el.focus({preventScroll:true});
    }
    ''')
 patch('post(f,"init",','if(f.focus&&f.restoreCommit&&s.id===current&&tab==="chat")f.el.focus();post(f,"init",')
 patch('value:f.value,focus:f.focus','value:f.value,focus:f.focus,restoreCommit:f.restoreCommit')
 patch('initialized=true;rev=m.rev;clearHistory(m.value);','''initialized=true;rev=m.rev;
      if(m.restoreCommit && isDraft && m.value){
        clearHistory("");root.focus();suppress=true;
        try{document.execCommand("insertText",false,m.value)}catch(e){}
        suppress=false;
        if(value()!==m.value)clearHistory(m.value);
        last=value();
      }else clearHistory(m.value);''')
 if not p.exists():p.write_bytes(s.encode())
 assert p.read_bytes()==s.encode()
 meta=read(f.with_suffix('.json'));meta.update(output=sha(p.read_bytes()),diagnostic='deferred',original=sha(f.read_bytes()))
 p.with_suffix('.json').write_text(json.dumps(meta));return p
if __name__=='__main__':
 with browser() as b:
  for i in (1,2):
   for mode in ['commit','cancel']:run(b,build(),mode,i)

