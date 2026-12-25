from cases import *
def network():
 yield next(cases())[0],True
 for a in ['an offline switch','an offline toggle','an offline switch for chat','an offline toggle for messages','an offline toggle and a glossary','a glossary and an offline switch','an offline switch for messaging']:
  yield 'Build a chapter workspace with chat and '+a+'.',True
 for a in ['no offline switch','an offline toggle for downloads','an offline switch for reading','a playback offline toggle','a presence offline switch','an offline switch icon','a dictionary offline toggle','an offline switch for the glossary','an offline toggle illustration','an offline switch for maps','an offline switch for availability','an offline toggle for music','an offline toggle for status','an offline switch for the reader','an offline toggle. Chat is online only','no offline toggle']:
  yield 'Build a chapter workspace with chat and '+a+'.',False
 for a in ['Build a reader with an offline switch','Build a chat app without an offline switch','Build a chat app. Do not include an offline toggle.','Make a book app with offline switch and downloads.']:
  yield a,False
if __name__=='__main__':
 for n in sys.argv[1:]:
  r=load(n)
  rows=[]
  for q,e in network():
   ids=r.plan(q)[0]
   h=r.guidance(q,True)
   ok=('outbox' in ids)==e and len(h)<=1450
   if not ok:print(n,q[:45],ids,len(h))
   rows.append(dict(q=q,want=e,ids=ids,chars=len(h),ok=ok))
  print(n,len(rows),sum(x['ok'] for x in rows))
  Path('net-'+n+'.json').write_text(json.dumps(rows,indent=2))






