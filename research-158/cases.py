from pathlib import Path
import sys,json,hashlib
q=Path('../research-157/brief.txt').read_text()
stem="Build an exhibition planner. Curators rewrite wall labels and chat with installers about each exhibit. "
cases=[]
def add(tag,p,combined,gallery=False):cases.append((tag,p,combined,gallery))
for place in [True,False]:
 for art in [True,False]:
  p=q if place else q.replace('gallery location','room number')
  if not art:p=p.replace('original illustration of its sculpture','artwork')
  add('place='+str(place)+' art='+str(art),p,True)
for k in ['gallery number','gallery location','gallery wing','gallery address','gallery floor']:
 add(k,stem+'Display the '+k+' for each exhibit.',True)
for k in ['an original illustration of each artifact','a botanical illustration of the specimen','an illustration of its sculpture']:
 add(k,stem+'Include '+k+' on each record.',True)
for k in ['image gallery','photo gallery','gallery of images']:
 add(k,stem+'Include a '+k+' with thumbnails and a lightbox.',False,True)
add('photo location','Build a photo gallery with thumbnails and show the gallery location on a map.',False,True)
add('map alone','Create a map of museum buildings. Show each gallery location and opening date.',False)
add('static','Create a static illustration of a museum desk where curators edit captions and chat.',False)
add('illustrated editor','Build a marketing page with an illustration of an editor where authors edit notes and chat.',False)
add('read only',stem.replace('rewrite','read')+'Include an illustration of each sculpture.',False)
add('disabled',stem.replace('and chat with installers','without chat')+'Show the gallery location.',False)
add('gallery management','Build a gallery of exhibit photos with keyboard navigation and editable captions.',False,True)
add('art request','Draw an illustration of a chat app with text editing.',False)
add('visualization','Create an infographic of how museum teams edit labels and chat.',False)
if __name__=='__main__':
 version=sys.argv[1]
 path=Path('../research-'+version+'/release/package/route.py')
 sys.path.insert(0,str(path.parent.resolve()))
 import route
 rows=[]
 for tag,msg,want,gallery in cases:
  ids=route.plan(msg)[0]
  h=route.guidance(msg,True)
  combined='focused field' in h and 'sent message' in h
  passed=combined==want and ('gallery' in ids)==gallery
  rows.append(dict(tag=tag,prompt=msg,want=want,gallery=gallery,ids=ids,hint=h,combined=combined,passed=passed))
  if not passed:print(tag,ids,combined,len(h))
 print(sum(x['passed'] for x in rows),len(rows))
 Path('result-'+version+'.json').write_text(json.dumps(dict(source=hashlib.sha256(path.read_bytes()).hexdigest(),rows=rows),indent=2))
