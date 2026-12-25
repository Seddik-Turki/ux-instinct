from pathlib import Path
old=Path('../research-34')
def change(f,*pairs):
 s=(old/f).read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 Path(f).write_text(s,encoding='utf8')
change('review.py',("root.parent/'research-33'","root.parent/'research-34'"),("Explode the timer,","Check the selected dial closely for stray lines. Explode the timer,"))
change('review.template.html',('Round 34','Round 36'),('round34','round36'),('instinct-34','instinct-36'),('Compare 2.11.2 with 2.12 on the same draft.', 'Compare 2.12 with 2.12.1 on the same draft.'),('2.12 on ','2.12.1 on '),('version212,','version2121,'))
change('verify.py',("'2.12 on'","'2.12.1 on'"))
change('audit.py',("['errata','escapement']","['escapement']"))
change('drift.py',("'research-33'","'research-34'"))
change('compare.py',("old=root.parent/'research-33'","old=root.parent/'research-34'"),("sys.path.insert(0,str(old))","sys.path.insert(0,str(root.parent/'research-33'))"),("('errata','astra'),",""),('2.12 phone','2.12.1 phone'),('2.12 desktop','2.12.1 desktop'),('2.11.2','2.12'))
change('bundle.py',("old=root.parent/'research-33'","old=root.parent/'research-34'"),("items+=[old/'metrics.py']","items+=[root.parent/'research-33/metrics.py',old/'isolate.json']"),("('escapement',old,'astra'),('errata',old,'sol')","('escapement',old,'astra')"),("Evidence.md precision.py isolate.py viewer.py escapement.py errata.py","precision.py isolate.py viewer.py escapement.py"),("Round-34","Round-36"),("v2.12.zip","v2.12.1.zip"),("==2","==1"))

