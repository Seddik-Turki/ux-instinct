from study import *
assert not (root/'freeze.json').exists()
for path,folder,h,target in [(root.parent/'research-440/UX-Instinct-v2.18.15-candidate.zip','prior','2afa36271c3ce91c272aed5c2699b04ceb408835ec352933a35ec3e37d5c6a8e','prior.txt'),(archive,'fix',sha(guide),'revised.txt')]:
 assert sha(path.read_bytes())==h
 d=root/folder;d.mkdir(exist_ok=True)
 with zipfile.ZipFile(path) as z:
  for f in ['library.json','route.py']:(d/f).write_bytes(z.read('package/'+f))
 msg=prompt('show1')
 event=subprocess.check_output([sys.executable,str(d/'route.py'),'hook-inline'],input=json.dumps(dict(prompt=msg)),encoding='utf8')
 hint=json.loads(event)['hookSpecificOutput']['additionalContext']
 (root/target).write_text(hint,encoding='utf8')
 print(folder,len(hint),hint[-520:])

