from pathlib import Path
old=Path('../research-31')
def change(name,*pairs):
 s=(old/name).read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 Path(name).write_text(s,encoding='utf8')
change('review.py',("('research-30' if name=='folio' else 'research-29')","'research-31'"),('Wait for Saved locally','Wait two seconds for autosave'))
change('review.template.html',('Round 31','Round 32'),('round31','round32'),('instinct-31','instinct-32'),('Compare 2.11.1 with the previous replay for each app. Folio uses 2.11 as its baseline and Axis uses 2.10.6.', 'Compare 2.11.1 and 2.11.2 on the same draft. The separate manual diagnostic is excluded.'),('2.11.1 on ','2.11.2 on '),('version2111,','version2112,'))
change('verify.py',('2.11.1 on','2.11.2 on'))
change('audit.py',("if app=='relay'","if app!='folio'"))
for file in ['decisions.py','save_boundary.py']:
 change(file,("research-30","research-31"))
change('drift.py',("['axis','folio']","['folio']"),("else 'research-30'","else 'research-31'"),("'2.11.1':","'2.11.2':"))

