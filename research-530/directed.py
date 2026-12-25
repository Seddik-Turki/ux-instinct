from pathlib import Path
import sys,time,json,hashlib,ctypes
from ctypes import wintypes
from contextlib import contextmanager
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-504'))
from natural import browser
sha=lambda x:hashlib.sha256(x).hexdigest()
read=lambda p:json.loads(p.read_text(encoding='utf8'))
stage=root/'directed/pleat'
dest=root/'directed/selvedge'
for d in [stage,dest]:d.mkdir(parents=True,exist_ok=True)
geometry=(root.parent/'research-504/visible.js').read_text()
@contextmanager
def application(b,file,w):
 context=b.new_context(viewport={'width':w,'height':844 if w==390 else 860},offline=True,service_workers='block')
 url='https://trial.invalid/'
 errors=[]
 context.route('**/*',lambda r:r.fulfill(body=file.read_bytes(),content_type='text/html; charset=utf-8') if r.request.url==url else r.abort())
 def tab():
  p=context.new_page()
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  p.goto(url,timeout=180000)
  p.evaluate('async()=>await document.fonts.ready')
  return p
 try:yield tab,errors
 finally:context.close()
import re
legacy=root.parent/'research-518'
s=(legacy/'chatcheck.py').read_text(encoding='utf8')
s=s[s.index("one='Cue"):s.index("if __name__")]
s=s.replace("(['Loans','Installation'] if n==509 else ['Food Court','Seed Exchange'])","['Fittings','Alterations']")
exec(s)
s=(legacy/'stagecheck.py').read_text(encoding='utf8')
exec(s[s.index('def sliders'):s.index('def batch')])
def test(files):
 with browser() as b:
  for f in files:
   if f.name.startswith('screen'):
    for w,h in [(680,360),(1280,860),(390,844)]:check(b,f,w,h)
   else:
    for kind in ['resize','keyboard','outside','room','insert','typing','same','replace','retype']:run(b,530,f,kind)
def watch():
 plan=read(root/'freeze.json')['plan']
 done=set()
 kernel=ctypes.WinDLL('kernel32',use_last_error=True)
 kernel.OpenProcess.restype=wintypes.HANDLE
 kernel.WaitForSingleObject.argtypes=[wintypes.HANDLE,wintypes.DWORD]
 handle=kernel.OpenProcess(0x100000,False,int(sys.argv[1]))
 while True:
  state=kernel.WaitForSingleObject(handle,0) if handle else 0
  assert state in (0,258)
  files=[]
  for j in plan:
   f=root/'outputs'/(j['id']+'.html')
   rec=f.with_suffix('.json')
   if f in done or not rec.exists() or state and time.time()-rec.stat().st_mtime<2:continue
   r=read(rec)
   if not r['valid']:continue
   assert j==r['job'] and sha(f.read_bytes())==r['output']
   files.append(f)
  if files:
   test(files)
   done.update(files)
   print(len(done),'of',len(plan),'checked',flush=True)
  if not state or len(done)==len(plan):break
  time.sleep(25)
if __name__=='__main__':watch()
