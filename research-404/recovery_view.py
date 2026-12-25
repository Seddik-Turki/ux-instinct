from pathlib import Path
p=Path('gallery_build.py');s=p.read_text()
s=s.replace("def pair(f):", """from blur import sequence
groups['blur']=sequence
labels.append('Focus loss and Redo')
names.append(['Initial pose','Lower arm drag','Undo','Upper arm drag','Return to tab','Late release','Redo lower arm','Reload'])
def pair(f):""")
s=s.replace("   rec=data[k];pic=", """   if m=='blur' and k not in data:
    assert not data['setup']
    img=file.with_suffix('.undo.jpg')
    res[m+'.'+k]=(img,'Skipped because Undo did not restore the initial pose. Showing last tested step.')
    continue
   rec=data[k];pic=""")
s=s.replace("   if m in motion:", "   if m in motion or m=='blur':")
s=s.replace("    msg+=' · '+", """    if m=='blur' and k=='away':msg+=' · '+('Focus lost' if data.get('focusLost') else 'Focus change unverified')
    msg+=' · '+""")
p.write_text(s)

