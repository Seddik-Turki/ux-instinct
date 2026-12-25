from restore import folder,message
from common import read,sha,matches
import json
paths={'button':'Send button','enter':'Enter','edit':'Edit then send'}
steps={'written':'Before reload','restoredView':'After reload','posted':'After action','reopened':'Reopen again'}
def options():
 return ''.join('<optgroup label="'+label+'">'+''.join('<option value="'+k+'.'+step+'">'+text+'</option>' for step,text in steps.items())+'</optgroup>' for k,label in paths.items())
def stem(f,action):
 return f.parent.parent.name.split('-')[-1]+'-'+f.stem+'.'+action
def trace(f,action):
 r=read(folder/(stem(f,action)+'.json'))
 assert not r.get('issue') and not r.get('errors'),r.get('issue')
 assert r['source']==matches(f)['output']
 return r
def views(f):
 pics={}
 for action in paths:
  r=trace(f,action)
  for step in steps:
   if step in r:
    image=folder/(stem(f,action)+'.'+step+'.jpg')
    assert sha(image.read_bytes())==r[step]
    if step=='written':text='Fitting note and unsent message entered.'
    elif step=='restoredView':text='Draft restored.' if r['restored'] else 'Draft missing or changed.'
    elif step=='posted':text=f"Messages posted · {r['count']} · Composer "+('empty' if r['cleared'] else 'still contains text')
    else:text=r['outcome']+' · '+('Note retained' if r['notes'] else 'Check note')
   elif r['outcome']=='Startup failed':
    image=f.with_suffix('.1280.jpg')
    text='Startup failed. Initial screen shown.'
   else:
    assert not r['restored']
    image=folder/(stem(f,action)+'.restoredView.jpg')
    text='Draft unavailable. No send attempted.'
   pics[action+'.'+step]=(image,text)
 return pics
def seeded(f,s):
 r=trace(f,'button')
 if 'storage' not in r:return s
 a='const m=new Map(__SAVED__)'
 assert s.count(a)==1
 seed=json.dumps(r['storage']).replace('<',r'\u003c')
 return s.replace(a,'const m=new Map([...'+seed+', ...__SAVED__])',1)
