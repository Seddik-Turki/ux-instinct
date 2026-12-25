from common import *
def adapt(f,s):
 if f.stem!='show2-astra-nudge':return s
 # Isolated preview only. The original editor and its parent share an origin outside the gallery.
 s=s.replace('window.parent.pinwheelEditorEvent(window,config.token,type,value);',"""parent.postMessage({channel:"pw-pane",token:config.token,type,value},"*");""")
 s=s.replace('    reset("");',"""    window.addEventListener('message',event=>{
      if(event.source!==parent || event.data?.token!==config.token || event.data.channel!=='pw-call')return;
      if(event.data.cmd==='reset')window.editor.reset(event.data.value);
      if(event.data.cmd==='focus')window.editor.focus()
    });
    reset("");""")
 s=s.replace('  function sendMessage() {',"""  function proxyFor(f){
    const call=(cmd,value)=>f.frame.contentWindow.postMessage({channel:'pw-call',cmd,value,token:f.token},'*');
    return {focus:()=>call('focus'),reset:v=>call('reset',v),composing:()=>f.composing,value:()=>f.text}
  }
  function sendMessage() {""")
 s=s.replace('fields.brief.frame.contentWindow.editor','proxyFor(fields.brief)').replace('f.frame.contentWindow.editor','proxyFor(f)')
 s=s.replace('    if (data.channel==="pinwheel-field-ready") {',"""    if(data.channel==='pw-pane'){
      window.pinwheelEditorEvent(e.source,data.token,data.type,data.value);
      return
    }
    if (data.channel==="pinwheel-field-ready") {""")
 assert 'pw-call' in s and 'proxyFor' in s and "event.source!==parent" in s
 return s
