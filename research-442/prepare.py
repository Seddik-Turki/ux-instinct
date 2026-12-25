from study import *
assert not (root/'freeze.json').exists()
for path,folder,h,target in [(root.parent/'research-436/UX-Instinct-v2.18.14-candidate.zip','prior','a51df2dd2d97950e5456adf2dc423254e9fc0a3aa64ad48e34662f3437168104','prior.txt'),(archive,'fix',sha(guide),'revised.txt')]:
 assert sha(path.read_bytes())==h
 d=root/folder;d.mkdir(exist_ok=True)
 with zipfile.ZipFile(path) as z:
  for f in ['library.json','route.py']:(d/f).write_bytes(z.read('package/'+f))
 msg=prompt('show1')
 event=subprocess.check_output([sys.executable,str(d/'route.py'),'hook-inline'],input=json.dumps(dict(prompt=msg)),encoding='utf8')
 hint=json.loads(event)['hookSpecificOutput']['additionalContext']
 (root/target).write_text(hint,encoding='utf8')
 print(folder,len(hint),hint[-520:])
