from cases import load,Path,json
apps=[Path('../research-'+str(n)+'/brief.txt').read_text() for n in [219,226]]
actions=['edit the casting brief','revise each location brief','draft the editorial brief','update a brand brief','rewrite the design brief','revise the client brief','edit a packaging brief','edit the project brief']
ends=['',' in each workspace',' for every job',' with colleagues',' on the project page',' from a phone',' alongside colleagues',', compare revisions']
false=['edit project brief settings','edit project brief deadlines','edit links to the project brief','edit the owner of the client brief','view the lighting brief','write a brief chat message','write a brief message','edit project brief attachments','edit a brief overview of costs','write a brief introduction to the team','edit a brief status update','edit the file containing the design brief','edit the time on the project brief','revise brief display preferences','update a URL for the creative brief','edit the design brief title']
for n in [243,247]:
 r=load(n)
 data=[]
 for q,expected in [(s,True) for s in apps]+[('Create an app to '+a+end+' and chat with the producer.',True) for a in actions for end in ends]+[('Create an app to '+a+' and chat with the producer.',False) for a in false]:
  h=r.guidance(q,True)
  result='Scope undo and redo' in h
  data.append(dict(q=q,expected=expected,actual=result,ok=expected==result,chars=len(h)))
 print(n,[(x['actual'],x['chars']) for x in data[:2]])
 for val in [True,False]:
  g=[x for x in data if x['expected']==val]
  print(val,sum(x['ok'] for x in g),len(g))
  print([x['q'][17:-28] for x in g if not x['ok']][:8])
 Path('matrix-'+str(n)+'.json').write_text(json.dumps(data,indent=2))





