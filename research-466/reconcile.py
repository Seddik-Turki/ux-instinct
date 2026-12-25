from comparison import *
p=lab/'Revision.html'
archive=lab/'capture-artifacts'/'initial'
s=get(archive/p.name)
assert get(p)==s
start=s.index('const records=')+len('const records=')
rows,end=json.JSONDecoder().raw_decode(s,start)
i=0
for row in rows:
 if row['id']!='undo466-show1-sol':continue
 for k in modifier.stops:
  name='show1-sol-prior.plain.'+k+'.jpg'
  key='plain.'+k
  assert base64.b64decode(row['samples'][0][key])==(archive/name).read_bytes()
  row['samples'][0][key]=base64.b64encode((lab/'modifiers'/name).read_bytes()).decode()
  i+=1
assert i==4,i
temp=lab/'Revision.tmp'
temp.write_text(s[:start]+json.dumps(rows).replace('<',r'\u003c')+s[end:],encoding='utf8')
temp.replace(p)
