from pathlib import Path
import hashlib,zipfile,json,re,subprocess,sys
old=Path('../research-112')
archive=old/'UX-Instinct-v2.17.14-candidate.zip'
digest=hashlib.sha256(archive.read_bytes()).hexdigest()
assert digest=='f2262c4b3941331566e6dd491843324480babe93ecb7bb7a5a83d383097c5318'
def read(f):return f.read_text(encoding='utf8')
def put(f,s):Path(f).write_text(s,encoding='utf8')
with zipfile.ZipFile(archive) as z:
 s=z.read('package/route.py').decode()
 Path('fix/library.json').write_bytes(z.read('package/library.json'))
a='Keep text clear of the model at phone and desktop widths.'
b='Check phone, split pane and desktop widths. Avoid tight tracking, clipped labels and overlapping text. Measure canvas labels, move or hide collisions and keep them off objects.'
assert s.count(a)==1
put('fix/route.py',s.replace(a,b))
for f in ['brief.txt','common.py','probe.py','scout.py','camera.py']:put(f,read(old/f))
put('host.py',re.sub(r"=='[0-9a-f]{64}'","=='"+digest+"'",read(old/'host.py').replace('research-110/UX-Instinct-v2.17.13','research-112/UX-Instinct-v2.17.14').replace('model_reasoning_effort="low"','model_reasoning_effort="medium"').replace('timeout=640','timeout=900')))
s=read(old/'study.py').replace('gpt-6.2-astra','gpt-6.3-astra').replace('gpt-6.1-sol','gpt-6.2-sol').replace("m,'nudge') for k in tasks for m in models","m,a) for k in tasks for m in models for a in (['control','nudge'] if (k=='stage1')==m.endswith('astra') else ['nudge','control'])")
put('study.py',s)
hint=json.loads(subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps(dict(prompt=read(Path('brief.txt')).strip())),encoding='utf8'))['hookSpecificOutput']['additionalContext']
assert 'Arrow keys nudge' in hint and 'overlapping text' in hint
put('revised.txt',hint)
put('protocol.md','Astra 6.3 and Sol 6.2 at medium reasoning. Two independent runs per arm and model, no extra design skill. Compare no skill to a frozen inline candidate with list navigation, cursor feedback and text clearance. Prompt unchanged from study 98 and free of shortcut or layout instructions. No app edits or quality retries. Score keyboard moves by list click and Tab separately, arrow direction in top view, focus and one-step history. Test drag, cancellation, interrupted and repeat moves. Inspect 390 phone, 600 split pane and 1280 desktop text bounds including canvas labels and check visible captures. Historical builds excluded from scores.')
print(len(hint))
