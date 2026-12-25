from prepare import *
import metrics
assert Path(metrics.__file__).resolve()==root/"metrics.py"
import time,ctypes,subprocess,urllib.request
from ctypes import wintypes
api=ctypes.WinDLL('kernel32',use_last_error=True)
api.OpenProcess.restype=wintypes.HANDLE
api.WaitForSingleObject.argtypes=[wintypes.HANDLE,wintypes.DWORD]
handle=api.OpenProcess(0x100000,False,int(sys.argv[1]))
def live():
 if not handle:return False
 x=api.WaitForSingleObject(handle,0)
 assert x in (0,258)
 return x==258
plan=validated()
out=root/'outputs'
frames=root/'frames';frames.mkdir(exist_ok=True)
url='http://127.0.0.1:48731/530/Review'
def update(title,ready=False,stop=False):
 count=len(list(out.glob('*.html')))
 total=len(list(frames.glob('*.json')))
 refresh='' if stop or ready else '<meta http-equiv="refresh" content="15">'
 link=f'<a href="{url}">Start the blind comparison →</a>' if ready else ''
 s=f"""<!doctype html><html lang=en><meta charset=utf-8>{refresh}<meta name=viewport content="width=device-width,initial-scale=1"><title>UX Instinct · Pilot</title>
 <style>body{{margin:12vh auto;padding:0 24px;max-width:640px;background:#f5f4ef;color:#1c3433;font:17px/1.55 system-ui}}header{{font-weight:600;letter-spacing:.11em;font-size:13px}}h1{{font:42px Georgia}}progress{{display:block;width:100%;accent-color:#146153;margin:8px 0 1.5rem}}a{{display:inline-block;color:white;background:#154e47;padding:12px 20px;border-radius:8px}}footer{{font-size:14px;margin-top:32px}}</style>
 <header>UX INSTINCT &nbsp; / &nbsp; DESIGN STUDY</header><h1>{title}</h1>
 <p>Pleat and Selvedge · Sol 6.2 and Astra 6.3 · Two runs each</p>
 <label>Apps generated &nbsp; <b>{count} / 16</b><progress value="{count}" max="16"></progress></label>
 <label>Opening views recorded &nbsp; <b>{total} / 48</b><progress value="{total}" max="48"></progress></label>
 {link}<footer>Updated {time.strftime('%H:%M:%S')} local time. {'Refreshes every 15 seconds.' if refresh else ''}</footer></html>"""
 temp=root/'progress.tmp';temp.write_text(s,encoding='utf8');temp.replace(root/'progress.html')
def main():
 completed=set()
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  while len(completed)<16:
   running=live()
   update('Recording opening views' if len(list(out.glob('*.html')))==16 else 'Generating apps')
   for j in plan:
    f=out/(j['id']+'.html')
    receipt=f.with_suffix('.json')
    if f in completed or not receipt.exists() or time.time()-receipt.stat().st_mtime<1 and running:continue
    rec=read(receipt)
    assert rec['valid'] and rec['job']==j and rec['output']==sha(f.read_bytes()) and rec['hint']==message(j)[1]
    a=render(f)
    for w,h in sizes:
     path=frames/f'{f.stem}-{w}.jpg'
     meta=read(path.with_suffix('.json')) if path.with_suffix('.json').exists() else capture(b,a,path,w,h)
     assert not meta['errors'] and sha(a.encode())==meta['app'] and sha(path.read_bytes())==meta['image']
     update('Recording opening views')
    completed.add(f)
    print(time.strftime('%T'),len(completed),'captured',flush=True)
   if len(completed)<16:
    if not running:raise RuntimeError('Generator ended before the complete batch')
    time.sleep(10)
  b.close()
 update('Verifying comparisons')
 subprocess.run([sys.executable,'-X','utf8','prepare.py'],check=True)
 with urllib.request.urlopen(url,timeout=90) as resp:assert resp.status==200 and b'submitVote' in resp.read()
 update('Eight pairs ready',True)
 print('Gallery ready',flush=True)
if __name__=='__main__':
 try:main()
 except Exception:
  update('Review preparation needs attention',stop=True)
  raise

