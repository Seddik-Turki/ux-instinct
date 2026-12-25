from common import *
def adapt(f,s):
 if f.stem=='show1-astra-nudge':
  i=s.index('function createEditor(')
  s=s[:i]+get(root/'fieldbridge.js')+'\n'+s[i:]
  x=s.index('  const doc=frame.contentDocument;')
  y=s.index('  f.area=area;',x)
  html=s[s.index('doc.write(',x)+10:s.index(');\n  doc.close()',x)]
  s=s[:x]+'  const script=f.kind==="script",area=document.createElement("textarea");\n  area.setAttribute("aria-label",script?"Rehearsal script":"Message to the director");area.placeholder=script?"Start writing your script…":"Write a message…";area.spellcheck=!script;\n  const source='+html+';\n'+s[y:]
  return s.replace('  area.value=f.text;', '  area.value=f.text;f.doc=connectPane(frame,area,source,!script);',1)
 if f.stem=='show2-sol-nudge':
  i=s.index('function setEditor(')
  s=s[:i]+get(root/'fieldbridge.js')+'\n'+s[i:]
  x=s.index('  const doc = frame.contentDocument;')
  y=s.index('  area.className = kind;',x)
  return (s[:x]+'  const area=document.createElement("textarea");\n'+s[y:]).replace('  area.scrollTop = scroll;', '  area.scrollTop = scroll;connectPane(frame,area,editorDocument,false);',1)
 if f.stem=='show2-astra-nudge':
  x=s.index('  const doc=frame.contentDocument;')
  y=s.index('  area.setAttribute("aria-label",frame.title);',x)
  html=s[s.index('doc.write(',x)+10:s.index(');\n  doc.close()',x)]
  return s[:x]+get(root/'fieldbridge.js')+'\n  const script=f.kind==="script",area=document.createElement("textarea");\n  const source='+html+';\n'+s[y:].replace('  area.value=f.value;', '  area.value=f.value;connectPane(frame,area,source,!script);',1)
 return s
