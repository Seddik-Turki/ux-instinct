from pathlib import Path
p=Path('gallery_build.py')
s=p.read_text().replace('def pair(f):',"""groups['orbit']=['side','turned','back']
labels.append('Camera orbit')
names.append(['Starting view','Orbit drag','Reverse drag'])
def pair(f):""").replace("   if m in motion or", """   if m=='orbit':
    assert sha(pic.read_bytes())==rec['sha']
    a,b=rec['angles']
    res[m+'.'+k]=(pic,f'Lower {a:g}° · Upper {b:g}° · Compare the model against the starting view.')
    continue
   if m in motion or""")
p.write_text(s)

