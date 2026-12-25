from source import *
def samples(f):
 r=read(local/(f.stem+'.json'))
 assert r['sha']==sha(f.read_bytes()) and not r.get('issue') and not r['errors']
 def show(k):
  d=r[k]
  return [str(d['first'])+' / '+str(d['second']),d['draft'] or 'Empty']
 return {'rooms':[show(k) for k in ['once','twice','other','restart','second','first','final1','final2']]}

