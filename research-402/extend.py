from pathlib import Path
p=Path('gallery_build.py')
s=p.read_text(encoding='utf8')
assert "groups.update" not in s
s=s.replace('def pair(f):',"""groups.update(retry=['second','sent','back','blur','reload','repeat'],newer=['second','changed','preview','after','back','reload'])
labels.extend(['Repeat delivery','Newer writing'])
names.extend([['Shared draft','Send from second tab','Return to first tab','Focus intro','After retry check','Retype and send'],['Second tab','Change draft in first tab','Second tab before Send','Check old Send','Return to new draft','Reopen']])
def pair(f):""")
s=s.replace("   rec=data[k];a,b,c=rec['values'];pic=file.with_suffix('.'+k+'.jpg')","""   rec=data[k];pic=file.with_suffix('.'+k+'.jpg')
   if m in ['retry','newer']:
    assert sha(pic.read_bytes())==rec['sha']
    notes=[]
    if not data['shared']:notes.append('Draft missing in tab two. Retyped for Send.')
    if m=='retry' and k=='reload':notes.append('Retried stale Send.' if data['retried'] else 'No stale retry.')
    if m=='retry' and k=='repeat':notes.append('Intentional new message.')
    if m=='newer' and k in ['after','back','reload']:notes.append('Old draft sent for processing.' if data['clicked'] else 'Older Send skipped.')
    notes.extend(['Original copies '+str(rec['sent']),'Draft '+(rec['draft'] or 'empty')])
    res[m+'.'+k]=(pic,' · '.join(notes))
    continue
   a,b,c=rec['values']""")
p.write_text(s,encoding='utf8')

