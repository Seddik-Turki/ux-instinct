"""Retain both original reports. Recheck the full publishing subset with a post-dispatch event read."""
from pathlib import Path as P
import hashlib,json,shutil,subprocess,sys
src=P('final_checks.py').read_text(encoding='utf-8-sig')
new=src.replace('queueMicrotask(()=>window.keySeen=e.defaultPrevented)','window.testSaveEvent=e').replace("E('window.keySeen')","E('window.testSaveEvent?.defaultPrevented')")
assert new!=src
P('corrected_checks.py').write_text(new,encoding='utf8')
for original,output in [('scored','corrected'),('replay','confirmed')]:
 P(output).mkdir(exist_ok=True)
 for f in P(original).glob('*.json'):
  if not f.name.startswith('press'):shutil.copyfile(f,P(output,f.name))
 subprocess.run([sys.executable,'corrected_checks.py',output],check=True)
script=P('unmask.py').read_text(encoding='utf-8-sig').replace("'scored','replay'","'corrected','confirmed'")
P('adjusted.py').write_text(script,encoding='utf8')
subprocess.run([sys.executable,'adjusted.py'],check=True)
