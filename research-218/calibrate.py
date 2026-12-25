from pathlib import Path
import subprocess,sys
root=Path.cwd()
out=root/'outputs'
for name in sys.argv[1:]:
 for folder,exts in [(out,'views orbit touch drag escape blur scopeclick'),(root,'released overlap repeat cancel repeatcancel late latecancel releaseonly')]:
  for ext in exts.split():
   f=folder/(name+'.'+ext)
   if not f.exists():continue
   assert not f.with_name(f.name+'.navy').exists()
   f.rename(f.with_name(f.name+'.navy'))
 for angle in ['front','back','right','left','orbit']:
  for f in out.glob(name+'.'+angle+'*.jpg'):
   f.rename(f.with_name(f.name+'.navy'))
for task in ['touch','scope','test','branch','release','views','orbit']:
 for name in sys.argv[1:]:
  r=subprocess.run([sys.executable,'-X','utf8',task+'.py',name],capture_output=True,encoding='utf8')
  print(name,task,r.returncode,(r.stderr or r.stdout)[-110:],flush=True)
