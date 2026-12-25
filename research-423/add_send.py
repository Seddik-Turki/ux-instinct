from pathlib import Path
p=Path('gallery_build.py')
s=p.read_text(encoding='utf8').replace('def smokePath(f):',"""from sent import record,steps as sendSteps
allm['sent']=sendSteps
sections.append(('Undo after Send',['First draft','Send','Second draft','Undo','Undo again','Redo','Reopen']))
def smokePath(f):""")
s=s.replace("  if m=='smoke':\n   path", """  if m=='sent':
   path=record(f);r=read(path)
   assert not r['errors'] and r['source']==matches(f)['output']
  elif m=='smoke':
   path""")
s=s.replace("    d=r[stage];img","    if m=='sent' and r.get('unavailable'):stage='before'\n    d=r[stage];img")
s=s.replace("    if m=='smoke':\n     caption","""    if m=='sent':
     caption=f"Draft {d['values'][2] or 'empty'} · Sent ×{d['sent']}"
    elif m=='smoke':
     caption""")
s=s.replace("if m=='restart':caption=","if m in ('restart','sent'):caption=")
p.write_text(s,encoding='utf8')

