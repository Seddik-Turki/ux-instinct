from pathlib import Path
s=Path('../research-412/gallery_build.py').read_text(encoding='utf8')
s=s.replace("from probe import *","from motion import *")
s=s[:s.index('from supplement')]+"""sections=[('Screen widths',['Desktop','Tablet','Phone']),('Focused Undo',['Edit all fields','Undo cover copy','Redo']),('Switch products',['Ember','Cove','Return','Reopen after final edit','Cove again']),('Restore edition',['Save','Move left cover and edit both texts','History','Restore','Reopen','Available editions','Try to recover newer writing']),('Undo restoration',['Changed pose and texts','Restored copy','Undo from cover copy','Redo'])]
allm.update(groups)
for side in ['Left','Right']:sections.append((side+' cover',['Initial pose','Drag','Release','Undo','Redo']))
for action in ['Escape','Switch tabs']:sections.append((action,['Initial pose','Drag right cover',action,'Move again and release','Reload']))
sections.append(('Camera orbit',['Initial pose','Drag background','Reverse drag']))
"""+s[s.index('sections[0]'):]
s=s[:s.index('previous=root')]+s[s.index('from restart import'):]
s=s.replace("(root/'earlier' if base==previous and m in ('essay','restart') else base/'checks')","(base/'checks')").replace("('408' if base==previous or n.endswith('control') else '412')","'414'")
s=s[:s.index("    elif m in ['queued'")]+s[s.index("    elif 'values' in d:"):]
s=s.replace('Label {marks(a)} · Essay {marks(b)}','Cover {marks(a)} · Packing {marks(b)}').replace('    res[m+', '    res[m+')
s=s.replace('   res[m+',"   if m not in ['layout','smoke','restart'] and 'angles' in d:caption=f\"L {d['angles'][0]:g}° · R {d['angles'][1]:g}° · \"+caption\n   res[m+")
s=s.replace("edit412-","fold414-").replace("Folio · Edition recovery","Triptych · Folding case").replace("Save an edition. Change both texts and start a message. Restore the edition, then try to recover the later writing. Check your draft.","Try both covers and orbit the case. Save a text edition, change the pose and the writing, then restore the text. Check what happens to chat.").replace("    if page=='Revision' and arm=='control':src=previous/'outputs';arm='nudge'","").replace("['Review','Revision']","['Review']")
Path('gallery_build.py').write_text(s,encoding='utf8')
