from cases_loader import *
import json
src=Path('../research-419/fix/route.py')
brief=Path('../research-419/brief.txt').read_text(encoding='utf8').strip()
original='The team saves and restores earlier versions of the writing.'
def examples():
 yes=['restores','recovers','reverts to','rolls back to','brings back','loads','can restore','can recover','can bring back','is restoring','is reverting to','is rolling back to','is recovering','is loading','is bringing back']
 cases=[(brief,True)]+[(brief.replace(original,'The curator '+verb+' earlier versions of the writing.'),True) for verb in yes]
 for text in ['The team never restores earlier versions of the writing.',"The team doesn't restore versions of the writing.",'The team only compares earlier versions of the writing.','A label reads "Restores previous versions".','Nobody restores earlier versions of the writing.','The app saves earlier versions without restoring them.','The curator restores previous versions of the mesh.','The curator restores older versions of the lighting model.','The curator recovers earlier versions of the camera settings.','The team rolls back to earlier versions of the software.','Earlier versions of the writing are read-only.','The curator saves an edition but cannot restore it.','The team views saved versions of the writing but never restores them.','The curator restores earlier versions of the files.','The app restores earlier versions of the chat messages.']:
  cases.append((brief.replace(original,text),False))
 return cases
if __name__=='__main__':
 s=src.read_text(encoding='utf8')
 old=r'restore|restored|restoring|recover|load (?:a |the )?(?:previous|earlier|older)|rollback|roll back|bring back|revert'
 new=r'restor(?:es?|ed|ing)|recover(?:s|ed|ing)?|load(?:s|ed|ing)? (?:a |the )?(?:previous|earlier|older)|rollback|roll(?:s|ed|ing)? back|bring(?:s|ing)? back|revert(?:s|ed|ing)?'
 assert s.count(old)==1
 a=s.index('def scene_text_restore(')
 b=s.index('def angular_checks(',a)
 body=s[a:b].replace(old,new).replace('no|without|omit|skip|never|disable|exclude|cannot|do not|don.t','no|nobody|without|omit|skip|never|disable|exclude|cannot|do not|does not|don.t|doesn.t')
 p=Path('candidate/route.py');p.write_text(s[:a]+body+s[b:],encoding='utf8')
 for name,file in [('before',src),('after',p)]:
  m=load(file);rows=[]
  for q,want in examples():
   cue=m.guidance(q,True)
   rows.append(dict(q=q,want=want,actual='Restore text editions' in cue,size=len(cue)))
  print(name,len(rows),[i for i,r in enumerate(rows) if r['want']!=r['actual']])
  Path(name+'-activation.json').write_text(json.dumps(rows,indent=2))
