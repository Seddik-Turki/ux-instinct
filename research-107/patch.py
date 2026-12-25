from pathlib import Path
s=Path('bundle.py').read_text(encoding='utf8')
s=s.replace("for doc in ['README.md','INSTALL.md']:", """ marker=b"cue=('Scope undo and redo to the focused field per room, even with empty history. '+history"
 assert data[sub+'/route.py'].count(marker)==1
 data[sub+'/route.py']=data[sub+'/route.py'].replace(marker,marker.replace(b"Scope undo",b"Use distinct text controls. Scope undo"))
for doc in ['README.md','INSTALL.md']:""").replace("h=get(root/'proposed.txt').strip()", """h=get(root/'proposed.txt').strip().replace('Scope undo','Use distinct text controls. Scope undo')
assert len(h)<=1450
Path('packaged.txt').write_text(h,encoding='utf8')""")
Path('final_bundle.py').write_text(s,encoding='utf8')
