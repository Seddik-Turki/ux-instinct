from trial import *
def check(mode,target):
 command=[sys.executable,'-X','utf8','smoke.py',target]
 with open(mode+'.log','w',encoding='utf8') as f:
  subprocess.run(command,stdout=f,stderr=subprocess.STDOUT,check=True,timeout=260)
 print(mode,P(mode+'.log').read_text(encoding='utf8',errors='replace')[:720],flush=True)
def live():
 with tempfile.TemporaryDirectory() as d:
  with zipfile.ZipFile('Local-review.zip') as z:z.extractall(d)
  proc=subprocess.Popen([sys.executable,'serve.py','--quiet'],cwd=d,stdout=subprocess.PIPE,text=True)
  try:
   url=proc.stdout.readline().strip()
   assert url.startswith('http://127.0.0.1:')
   check('live',url)
  finally:
   proc.terminate();proc.wait()
if __name__=='__main__':
 verify()
 for _ in range(100):
  if len(list(P('runs').glob('*.json')))==96:break
  time.sleep(7)
 else:raise RuntimeError('builds not ready')
 subprocess.run([sys.executable,'deck.py'],check=True)
 subprocess.run([sys.executable,'bundle.py','review'],check=True)
 with cf.ThreadPoolExecutor(2) as pool:
  a=pool.submit(check,'offline','Compare.html')
  b=pool.submit(live)
  a.result();b.result()

