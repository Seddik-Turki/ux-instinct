import modifier
from modifier import *
n='show1-sol-prior';m='plain'
r,old=data(out/(n+'.html'),m)
modifier.folder=folder.parent/'new_capture';modifier.folder.mkdir(exist_ok=True)
with browser() as b:observe(b,n,m)
s,p=data(out/(n+'.html'),m)
for k in stops:
 assert r[k]['page']==s[k]['page'] and r[k]['angles']==s[k]['angles']
assert r['source']==s['source'] and r['events']==s['events']
print('matched',p)
