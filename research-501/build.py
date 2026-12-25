from pathlib import Path
src=Path('../research-479')
s=(src/'comparison.py').read_text(encoding='utf8')
s=s.replace('folio479','fold501').replace("['control','prior']","['control','nudge']").replace('Folio · Send from another tab','Halftone · Remote send').replace('Type a draft in Chat','Write a draft')
s=s[:s.index(" p=lab/(page")]+s[s.index("if __name__"):]
Path('comparison.py').write_text(s,encoding='utf8')
for k in ['steps.py','ballot_test.py','verify.py','render449.py','failures.json']:
 s=(Path('../research-497')/k).read_text(encoding='utf8').replace('497','501').replace('snapshot-64','snapshot-66').replace('storage-64','storage-66').replace('Round 501 · Halftone','Round 501 · Remote send')
 s=s.replace('==83','==18').replace('Replace while held · Run 1','Click before typing').replace('replace1.draft','click.draft').replace('idle2.final','direct.reopen')
 Path(k).write_text(s,encoding='utf8')

