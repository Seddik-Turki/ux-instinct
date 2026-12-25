from pathlib import Path
old=Path('../research-144/build.py').read_text()
code=old[:old.index("anchor=")].replace('research-140','research-144')+"""a='Switch mid-draft and return. On success replace only the matching composer and rebind handlers. Never revive a sent message. Preserve failed and newer drafts.'
b='Switch mid-draft and return. On success replace matching composer, rebind handlers. After Send type again without clicking. Never steal focus or revive a sent message. Keep failed and newer drafts.'
assert src.count(a)==1
src=src.replace(a,b)
"""+old[old.index("for n in ['package/route.py'"):].replace("2.17.27","2.17.28").replace("2.17.26","2.17.27").replace("['direct Send click',","['without clicking','Never steal focus','direct Send click',").replace("for study in [108,113,114,119,122,128]","for study in [108,113,114,119,122,128,139]").replace("if study in [122,128]","if study in [122,128,139]")
Path('build.py').write_text(code)
p=Path('coverage.py')
p.write_text(p.read_text().replace('[140,144]','[144,148]'))


