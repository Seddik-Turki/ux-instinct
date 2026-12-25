import grade441 as audit
names=dict(wait='Redo · Wait',escape='Redo · Escape',switch='Redo · Switch tabs',competing='Redo · Change the other wing')
labels=dict(start='Start',move='Tilt first wing',undo='Undo',inherited='Second tab opens',drag='Drag again',away='Second tab',**{'return':'Return'},release='Release late',redo='Redo',reopen='Reopen')
def seq(m):
 return [k for k in labels if (m=='competing' or k not in ['away','inherited']) and (m!='wait' or k not in ['drag','return','release'])]
def options():
 return ''.join('<optgroup label="'+title+'">'+''.join('<option value="pending.'+m+'.'+step+'">'+labels[step]+'</option>' for step in seq(m))+'</optgroup>' for m,title in names.items())
def pair(f,broken=False):
 res={}
 for m in names:
  if not broken:t=audit.load_trial(f.stem,m)
  for k in seq(m):
   key='pending.'+m+'.'+k
   if broken:res[key]=None,'The app did not start in this test.'
   else:
    a,b=t[k]['angles']
    res[key]=audit.base/(f.stem+'.'+m+'.'+k+'.jpg'),f'Wing 1 {a:g}° · Wing 2 {b:g}°'
 return res
