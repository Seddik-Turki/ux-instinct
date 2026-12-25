from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-355').resolve()))
from compare import *
steps={'typed':'Edit prose and start a message','delivered':'Send in the linked tab','returned':'Go back to the first tab','undo':'Undo in chat','redo':'Redo in chat','later':'Start the next draft','fresh':'Reopen from storage'}
def describe(f):
 d=read(lab/(f.stem+'.json'))
 assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors']
 assert d['typed']['chat']=='Amber 536' and d['delivered']['copies']==1
 return {k:'Message copies in chat: '+str(d[k]['copies'])+'. Draft: '+(d[k]['chat'] or 'empty')+'. Manuscript edit: '+('present' if d[k]['note'] else 'absent')+'.' for k in steps}
if __name__=='__main__':
 html=get(root/'visual.html')
 a=html.index('<optgroup')
 b=html.index('<optgroup',html.index('value="close-chat"'))
 (lab/'visual.html').write_text(html[:a]+'<optgroup label="Send and undo">'+''.join('<option value="'+k+'">'+v+'</option>' for k,v in steps.items())+'</optgroup>'+html[b:],encoding='utf8')
 (lab/'visual.js').write_text(get(root/'visual.js'),encoding='utf8')
 s=get(root/'compare.py')
 s=s[s.index('def build():'):]
 s=s[:s.index('for step in')]+ 'for step in steps:'+s[s.index(chr(10)+'     image='):]
 s=s.replace('image=out/','image=lab/').replace('355','366').replace('Errata · Pair','Errata · Send and undo · Pair').replace('Round 366 · Errata','Round 366 · Errata after sending')
 a=s.index('Edit the first story')
 b=s.index("?'\u0029",a)
 s=s[:a]+'Edit the manuscript and type a chat draft. Use Link tab and send there. Back in the original chat, undo and redo. Does a sent draft come back?'+s[b+1:]
 exec(s)
