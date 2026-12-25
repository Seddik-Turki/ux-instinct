from repeat import *
def adjust(text,bg):
 for step in range(256):
  for anchor in (0,255):
   c=[round(v+(anchor-v)*step/255) for v in text]
   if ratio(c,bg)>=4.6:return c
 return text
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n,run,m,arm,f,r in jobs():
  if (str(n)+'-'+f.stem) not in ['515-show1-astra-nudge','509-show1-astra-control']:continue
  p,fr=pages(b,n,f,390,844)
  for _ in range(3):
   a,orig=probe(p,fr)
   if sum('ratio' in x for x in a)>10:break
  edits={x['i']:adjust(x['color'],x['bg']) for x in a if x.get('ratio',10)<4.5 and not x['large']}
  assert edits
  fr.evaluate("""edits=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,i=0;while(n=w.nextNode()){i++;if(edits[i])n.parentElement.style.setProperty('color','rgb('+edits[i].join(',')+')','important')}}""",edits)
  p.wait_for_timeout(600)
  z,after=probe(p,fr)
  assert [(x['i'],x['rect']) for x in a]==[(x['i'],x['rect']) for x in z]
  scores={x['i']:x.get('ratio') for x in z if x['i'] in edits}
  print(n,len(edits),scores,flush=True)
  orig.save(str(n)+'-before.png');after.save(str(n)+'-after.png')
  Path(str(n)+'-patch.json').write_text(json.dumps(dict(edits=edits,before=a,after=z)))
  p.close()
 b.close()
