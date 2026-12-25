from pathlib import Path
def patch(k,a,b):
 p=Path(k)
 s=p.read_text(encoding='utf8')
 assert s.count(a)==1,a
 p.write_text(s.replace(a,b),encoding='utf8')
p=Path('compare.py')
s=p.read_text(encoding='utf8')
s=s[:s.index('    test={}')] + """    tests.append({})
    extra={}
    for key in ['pick.start','pick.arrow','cancel.held','cancel.cancel','resize.held','resize.tiny','resize.drop']:
     image=f.with_suffix('.'+key+'.jpg')
     if image.exists():extra[key]=base64.b64encode(image.read_bytes()).decode()
""" +s[s.index('    samples.append'):]
s=s.replace('for w in [320,390,600,768,1280]})','for w in [320,390,600,768,1280]} | extra)')
s=s[:s.index("task='In Lantern")]+"""task='Pick the blue column and tap →. Try Escape during a drag. Edit the script and type a chat draft. Switch plays, then come back. What stayed in place?'))
"""+s[s.index(' s=get(root.parent'):]
s=s.replace('<button id="openLab">Try conflicting drafts</button>','').replace('Compare sizes','Sizes & gestures').replace("get(lab/'lab.html')+",'').replace("get(lab/'lab.js')+chr(10)+",'')
p.write_text(s,encoding='utf8')
patch('visual.html','First impressions','Recorded previews')
patch('visual.html','Captured width','Screen size or recorded step')
patch('visual.html','</select>','<optgroup label="Keyboard"><option value="pick.start">Before picking</option><option value="pick.arrow">After →</option></optgroup><optgroup label="Cancel"><option value="cancel.held">During drag</option><option value="cancel.cancel">After Escape</option></optgroup><optgroup label="Orbit and resize"><option value="resize.held">Before resize</option><option value="resize.tiny">After 2 px</option><option value="resize.drop">After release</option></optgroup></select>')
patch('visual.js'," img.src='data:image/jpeg;base64,'+records[index].samples[j===sides[index]?1:0][w];",""" const picture=records[index].samples[j===sides[index]?1:0][w];
 if(picture) img.src='data:image/jpeg;base64,'+picture;
 else img.removeAttribute('src');""")
patch('visual.js'," img.alt='Version '+labels[j]+' at '+w+' pixels';"," img.alt='Version '+labels[j]+' · '+(picture?$('lookWidth').selectedOptions[0].textContent:'Step unavailable');")
