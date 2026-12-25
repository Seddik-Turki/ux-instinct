from common import *
def adapt(f,s):
 if f.stem=='show1-sol-nudge':
  x=s.index("    const doc = frame.contentDocument;")
  y=s.index("    input.setAttribute('aria-label', title);",x)
  style=s[s.index('    style.textContent = ',x):s.index('    doc.head.append(style);',x)]
  return s[:x]+get(root/'fieldbridge.js')+"""
    const style={},input=document.createElement('textarea');
"""+style+s[y:].replace('    doc.body.append(input);',"""    const source='<html lang="en"><head><!--style--></head><body><textarea></textarea></body></html>'.replace('<!--style-->','<style>'+style.textContent+'</style>');
    connectPane(frame,input,source,false);""",1)
 if f.stem=='show1-astra-nudge':
  x=s.index('    const doc = frame.contentDocument;')
  y=s.index('    field.node = node;',x)
  html=s[s.index('doc.write(',x)+10:s.index(');\n    doc.close()',x)]
  s=s[:x]+get(root/'fieldbridge.js')+'\n    const brief = field.name === "brief", node=document.createElement("textarea");\n    const source='+html+';\n'+s[y:]
  s=s.replace('    node.value = text;', '    node.value = text; const doc=connectPane(frame,node,source,!brief);',1)
  return s.replace('field.frame.contentDocument.activeElement === node &&','')
 if f.stem=='show2-sol-nudge':
  x=s.index('    const doc = frame.contentDocument;')
  y=s.index('    input.setAttribute("aria-label", this.label);',x)
  html=s[s.index('doc.write(',x)+10:s.index(');\n    doc.close()',x)].replace('<body></body>','<body><textarea></textarea></body>')
  return s[:x]+get(root/'fieldbridge.js')+'\n    const input=document.createElement("textarea");\n    const source='+html+';\n'+s[y:].replace('    doc.body.append(input);','    connectPane(frame,input,source,false);',1)
 if f.stem=='show2-astra-nudge':
  x=s.index('    const doc=frame.contentDocument;')
  y=s.index('    f.area=area;',x)
  html=s[s.index('doc.write(',x)+10:s.index(');\n    doc.close()',x)]
  bridge=get(root/'fieldbridge.js')
  bridge=bridge.replace("if(k==='ready'){","if(k==='measure'){frame.style.height=Math.max(36,Math.min(166,Number(d.height)||36))+'px';return} if(k==='ready'){")
  bridge=bridge.replace("  const post=", """  function measure(){
   const saved=a.scrollTop;
   a.style.height='1px';
   const height=Math.max(enter?36:50,Math.min(enter?124:166,a.scrollHeight+1));
   a.style.height=height+'px';a.scrollTop=saved;
   parent.postMessage({paneEvent:'measure',height},'*')
  }
  a.addEventListener('input',measure);
  const post=""").replace('a.scrollTop=x[5]', 'a.scrollTop=x[5];measure()')
  s=s[:x]+bridge+'\n    const isBrief=f.name==="brief",area=document.createElement("textarea");\n    const source='+html+';\n'+s[y:]
  s=s.replace('    area.defaultValue=f.text;','    area.defaultValue=f.text; const doc=connectPane(frame,area,source,!isBrief);',1)
  i=s.index('  function fitEditor(f) {')
  j=s.index('\n  }',i)
  return s[:i]+'  function fitEditor(f) {'+s[j:]
 return s
