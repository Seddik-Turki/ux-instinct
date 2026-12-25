from pathlib import Path
def patch(f,a,b):
 p=Path(f);s=p.read_text(encoding='utf8')
 assert s.count(a)==1,(f,a)
 p.write_text(s.replace(a,b),encoding='utf8')
patch('replay.html','</select>',"""<optgroup label="Press Right four times"><option value="Front">Front view</option><option value="Right">Right view</option><option value="Back">Back view</option><option value="Left">Left view</option></optgroup></select>""")
patch('replay.js','let step=0;',"""const presets=['Front','Right','Back','Left'];
for(const v of presets)cues[v]=[v+' view. Select the blue planter.',v+' view after four taps on Right. Which way did it move on screen?'];
let step=0;""")
patch('replay.js',"const key=mode!==","const key=presets.includes(mode)?['before','after'][step]:mode!==")
patch('traces.py','def probe(f):',"""views=['Front','Right','Back','Left']
def probe(f):""")
patch('traces.py',' return r',""" for v in views:
  label=f.stem+'.'+v
  d=read(root/'camera'/(label+'.json'))
  assert not d.get('issue') and not d['errors'] and d['source']==matches(f)['output'],(f,v,d.get('issue'))
  r[v]=[d['initial'],d['final']]
  for pos in ['before','after']:
   r['images'][v+pos]=base64.b64encode((root/'camera'/(label+'.'+pos+'.jpg')).read_bytes()).decode()
 return r""")
patch('verify.py','for mode,steps in fields.items():',"""for mode,steps in {**fields,**{v:['initial','final'] for v in views}}.items():""")
patch('verify.py',"read(out/(name+'.'+mode))","read(root/'camera'/(name+'.'+mode+'.json')) if mode in views else read(out/(name+'.'+mode))")
patch('verify.py',"if mode=='reload':","if mode=='reload' or mode in views:")
patch('verify.py',"assert base64.b64decode(pic.split(',')[1])==(out/(order[j]+'.'+k+'.jpg')).read_bytes()", """expected=root/'camera'/(order[j]+'.'+mode+'.'+['before','after'][idx]+'.jpg') if mode in views else out/(order[j]+'.'+k+'.jpg')
        assert base64.b64decode(pic.split(',')[1])==expected.read_bytes()""")
patch('verify.py','len(checks)==592','len(checks)==720')
