from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-355').resolve()))
from compare import *
steps={'shared':'Second tab opens','sent':'First tab sends','returned':'Back to the second tab','edited':'Edit the manuscript there','fresh':'Reopen from storage'}
def describe(f):
 d=read(lab/(f.stem+'.json'))
 assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors']
 assert d['shared']['text']=='Ceramic 248' and d['sent']['copies']==1
 return {k:'Message copies in chat: '+str(d[k]['copies'])+'. Draft: '+(d[k]['text'] or 'empty')+'. Manuscript edit: '+('present' if d[k]['prose'] else 'absent')+'.' for k in steps}
if __name__=='__main__':
 html=get(root/'visual.html')
 a=html.index('<optgroup')
 b=html.index('<optgroup',html.index('value="close-chat"'))
 (lab/'visual.html').write_text(html[:a]+'<optgroup label="Two tabs">'+''.join('<option value="'+k+'">'+v+'</option>' for k,v in steps.items())+'</optgroup>'+html[b:],encoding='utf8')
 (lab/'visual.js').write_text(get(root/'visual.js'),encoding='utf8')
 s=get(root/'compare.py')
 s=s[s.index('def build():'):]
 s=s[:s.index('for step in')]+ 'for step in steps:'+s[s.index(chr(10)+'     image='):]
 s=s.replace('image=out/','image=lab/').replace('355','362').replace('Errata · Pair','Errata · Two tabs · Pair').replace('Round 362 · Errata','Round 362 · Errata across tabs')
 a=s.index('Edit the first story')
 b=s.index("?'\u0029",a)
 s=s[:a]+'Start a chat draft and use Link tab. Send in the original. Edit the manuscript in the linked tab. Close it, then link again. Did the sent message survive without reviving the draft?'+s[b+1:]
 exec(s)
