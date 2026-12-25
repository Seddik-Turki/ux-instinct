from common import *
def adapt(f,s):
 if f.stem!='show2-astra-nudge':return s
 bridge=get(root/'fieldbridge.js')
 bridge=bridge.replace("if(k==='ready'){","if(k==='measure'&&enter){frame.style.height=Math.max(36,Math.min(112,Number(d.height)||36))+'px';return} if(k==='ready'){")
 bridge=bridge.replace("  const post=", """  function measure(){
   if(!enter)return;
   const saved=a.scrollTop;
   a.style.height='36px';
   const height=Math.max(36,Math.min(112,a.scrollHeight));
   a.style.height=height+'px';a.scrollTop=saved;
   parent.postMessage({paneEvent:'measure',height},'*')
  }
  a.addEventListener('input',measure);
  const post=""").replace('a.scrollTop=x[5]', 'a.scrollTop=x[5];measure()')
 bridge=bridge.replace("'select','keydown','scroll'","'select','keydown','keyup','scroll'").replace("if(k==='keydown')","if(k==='keydown'||k==='keyup')").replace("if(k==='keydown'){","if(k==='keydown'||k==='keyup'){")
 s=s.replace('  const doc=frame.contentDocument;',bridge)
 x=s.index('  doc.open();')
 y=s.index('  f.el=el;',x)
 html=s[s.index('doc.write(',x)+10:s.index(');\n  doc.close()',x)]
 s=s[:x]+'  const el=document.createElement("textarea");\n  const source='+html+';\n'+s[y:]
 s=s.replace('  el.value=f.revision.text;','  el.value=f.revision.text;connectPane(frame,el,source,!isBrief);',1)
 x=s.index('function resizeChat(f){')
 y=s.index('\n}',x)
 return s[:x]+'function resizeChat(f){'+s[y:]

