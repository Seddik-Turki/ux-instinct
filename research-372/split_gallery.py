from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-355').resolve()))
from compare import *
from split import stages as steps
def describe(f):
 d=read(lab/(f.stem+'.json'))
 assert d['source']==matches(f)['output'] and d.get('setup') and not d.get('issue') and not d['errors']
 lines={}
 for k in steps:
  prose,chat=d[k]
  marker='Flax 680' if k not in ['other','check','again'] else 'River 210'
  state='present' if marker in prose else 'absent'
  lines[k]=f'The {marker} edit is {state}. '+('The draft reads “'+chat+'”.' if chat else 'The draft is empty.')
 return lines
if __name__=='__main__':
 html=get(root/'visual.html')
 a=html.index('<optgroup')
 b=html.index('<optgroup',html.index('value="close-chat"'))
 (lab/'visual.html').write_text(html[:a]+'<optgroup label="Story history">'+''.join('<option value="'+k+'">'+v+'</option>' for k,v in steps.items())+'</optgroup>'+html[b:],encoding='utf8')
 (lab/'visual.js').write_text(get(root/'visual.js'),encoding='utf8')
 s=get(root/'compare.py')
 s=s[s.index('def build():'):]
 s=s[:s.index('for step in')]+ 'for step in steps:'+s[s.index(chr(10)+'     image='):]
 s=s.replace('image=out/','image=lab/').replace('355','372').replace('Errata · Pair','Errata · Story history · Pair').replace('Round 372 · Errata','Round 372 · Errata across stories')
 a=s.index('Edit the first story')
 b=s.index("?'\u0029",a)
 s=s[:a]+'Edit the manuscript and chat draft on two stories. Return to the first manuscript and undo once. Check the other story before trying Redo. Which text changed?'+s[b+1:]
 exec(s)
