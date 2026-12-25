from pathlib import Path
import hashlib,json,subprocess,sys,zipfile
root=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
version='2.18.40'
archive=root/f'UX-Instinct-v{version}-candidate.zip'
assert sha(archive.read_bytes())=='57eb77b9a986d2270522b7a12fb8dacdc8af059828e2822f9f636ebb428bce62'
def route(folder,q):
 e=subprocess.check_output([sys.executable,'-X','utf8',str(folder/'route.py'),'hook-inline'],input=json.dumps({'prompt':q}),encoding='utf8',cwd=folder)
 return json.loads(e)['hookSpecificOutput']['additionalContext']
def message(job):
 q=(root/(job['app']+'.txt')).read_text(encoding='utf8').strip()
 hint=''
 if job['arm']=='skill':
  hint=route(root/'release/package',q)
  assert hint==(root/(job['app']+'-cue.txt')).read_text(encoding='utf8').strip()
 return q+('\n\n'+hint if hint else ''),hint
def sign():
 frozen=['sample.js','metrics.py','prepare.py','ballot.py','task.js','task.html','release/ux-instinct/scripts/visual-probe.js','freeze.py','protocol.md',archive.name,'host.py','run.py','release/package/route.py','release/package/library.json','screen.txt','wardrobe.txt','screen-cue.txt','wardrobe-cue.txt']
 files={k:sha((root/k).read_bytes()) for k in frozen}
 with zipfile.ZipFile(archive) as z:
  for n in ['route.py','library.json']:
   assert z.read('package/'+n)==(root/'release/package'/n).read_bytes()
 plan=[]
 for repeat in range(1,3):
  for idx,app in enumerate(['screen','wardrobe']):
   for m,model in enumerate(['gpt-6.2-sol','gpt-6.3-astra']):
    for arm in (['skill','control'] if (idx+m+repeat)%2 else ['control','skill']):
     j=dict(app=app,repeat=repeat,model=model,arm=arm)
     msg,hint=message(j)
     assert bool(hint)==(arm=='skill') and len(hint)<=1450
     j['digest']=sha(msg.encode())
     j['id']=f"{app}-{model.split('-')[-1]}-{repeat}-{arm}"
     plan.append(j)
 assert len(set(j['id'] for j in plan))==len(plan)==16
 return dict(files=files,version=version,plan=plan)
if __name__=='__main__':
 assert not (root/'freeze.json').exists()
 manifest=sign()
 (root/'freeze.json').write_text(json.dumps(manifest,indent=2))
 print('Frozen',len(manifest['plan']))
