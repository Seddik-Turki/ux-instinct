from common import *
def preview(f):
 code=get(f)
 if f.stem=='show2-astra-prior':
  pos=code.index('  const doc = frame.contentDocument;')
  html=code[code.index('doc.write(',pos)+10:code.index(');\n  doc.close();',pos)]
  stop=code.index('  textarea.setAttribute("aria-label"',pos)
  code=code[:pos]+'  const textarea=embeddedField(frame,'+html+',notes);\n'+code[stop:]
  code=code.replace('f.frame.contentDocument.execCommand(command, false, null);','textarea.command(command);')
  code=code.replace('<script>','<script>\n'+get(root/'bridge.js')+'\n',1)
  assert 'embeddedField(frame,html,isNotes)' in code
 return render(code)

