from common import *
def adapt(f,raw):
 if f.stem=='show1-astra-nudge':return first(raw)
 if f.stem!='show2-astra-nudge':return raw
 assert matches(f)['valid']
 start=raw.index('function createField(')
 s=raw[:start]+get(root/'editor-host.js')+'\n'+raw[start:]
 x=s.index('  const doc=frame.contentDocument;')
 y=s.index('  input.setAttribute("aria-label"',x)
 html=s[s.index('doc.write(',x)+10:s.index(');\n  doc.close()',x)]
 s=s[:x]+'  const input=document.createElement("textarea");\n  const source='+html+';\n'+s[y:]
 s=s.replace('  fields.set(fieldId(p.id,f),s);','  fields.set(fieldId(p.id,f),s);\n  connectField(frame,input,source,chat);')
 s=s.replace('&&s.frame.contentDocument.activeElement===s.input','')
 x=s.index('function resizeField(s){')
 y=s.index('function showFields()',x)
 return s[:x]+"""function resizeField(s){if(s&&!s.frame.hidden&&s.f!=='chat')s.input.reflow()}
function keepCaretVisible(s){}
"""+s[y:]
def first(raw):
 host=get(root/'editor-host.js')
 host=host.replace("'compositionstart','compositionend','input','blur'","'compositionstart','compositionend','input','focus','blur'").replace("['blur','input'","['focus','blur','input'")
 host=host.replace('input.reflow=',"input.command=cmd=>call('command',[cmd]);input.reflow=").replace("if(offprint==='init')","if(offprint==='command'&&['undo','redo'].includes(args[0]))document.execCommand(args[0],false,null);else if(offprint==='init')")
 host=host.replace("if(!chat&&d.height>0)frame.style.height=Math.max(220,d.height+12)+'px'","if(chat&&d.height>0)frame.style.height=Math.min(130,Math.max(35,d.height))+'px'")
 host=host.replace("if(chat||!t.clientWidth)return;","if(!chat||!t.clientWidth)return;").replace("if(chat||t.selectionStart!==t.selectionEnd)return;","return;")
 host=host.replace("key:'Enter',cancelable:true","key:d.key,repeat:d.repeat,cancelable:true").replace("if(!chat||e.key!=='Enter'||","if((e.key!=='Escape'&&(!chat||e.key!=='Enter'))||").replace("post(k,{value:t.value","post(k,{key:e.key,repeat:e.repeat,value:t.value")
 s=raw.replace('function makeFrame(s){',host+'\nfunction makeFrame(s){')
 x=s.index('  const doc=frame.contentDocument;')
 y=s.index('  input.setAttribute("aria-label"',x)
 html=s[s.index('doc.write(',x)+10:s.index(');\n  doc.close()',x)]
 s=s[:x]+'  const input=document.createElement("textarea");\n  const source='+html+';\n'+s[y:]
 s=s.replace('  s.input=input;','  s.input=input;\n  connectField(frame,input,source,chat);')
 s=s.replace('s.frame.contentDocument.execCommand(command,false,null)','s.input.command(command)')
 return s[:s.index('function resizeChat(s)')]+"""function resizeChat(s){if(s&&!s.frame.hidden)s.input.reflow()}
"""+s[s.index('function syncField(s)'):]
