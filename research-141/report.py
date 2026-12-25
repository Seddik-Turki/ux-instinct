from samples import *
import zipfile
table=['| Check | Without | Assisted |','|---|---:|---:|']
for mode in ['hold','release']:
 groups=[]
 for arm in ['control','nudge']:
  rows=[]
  for f in sorted(out.glob('stage*-'+arm+'.html')):
   samples(f)
   r=read(Path(f.stem+'.'+mode+'.json'))
   rows.append(r)
  assert len(rows)==4
  groups.append(rows)
 for k,label in [('stable','No movement on selection or repeat'),('freshOnly','Fresh Right moves bench only'),('grouped','Two separate edits with Undo and Redo')]:
  table.append('| '+mode.title()+' · '+label+' | '+' | '.join(str(sum(v[k] for v in g))+'/4' for g in groups)+' |')
assert len(read(Path('sequence.json')))==288
for n in ['live','held']:
 rr=read(Path(n+'Review.json'))
 assert len(rr)==16 and sum(r['right'] for r in rr)==15
print(*table,sep='\n')
Path('README.md').write_text("""# Bayline · Changing the selection with Right held

[Blind comparison](http://127.0.0.1:48731/141/Review). Choose Hold through selection. Compare the bench X immediately before and after releasing the key. The arrows also work inside the live apps.

New interactions on eight original study 117 builds, two runs per model and arm. The skill was 2.17.18. This experiment tests existing behaviors and does not measure a newer release.

"""+'\n'.join(table)+"""

The browser received three Right keydowns on the kiln. After a mouse click selected the workbench, two additional repeated keydowns came before keyup. The comparison case released before clicking. Both cases then used one fresh Right tap, two Undos and two Redos. All three objects' displayed coordinates were checked. The comparison table in the app shows the two X coordinates. This benchmark favors preventing accidental motion after a change of selection. Continuing to move the newly selected object could be a deliberate choice in another tool.

All four unassisted apps moved the bench by 0.10 to 0.20 m on the continued key. All four assisted apps waited for the next press. All eight moved only the bench on a fresh press. The unassisted apps also lacked the full history behavior in the release-first case.

Verified all 288 replay rows. There were two separate live checks at two widths. Each moved the kiln in 15 of 16 panels. The first missed a desktop assisted panel in Sol run two. The second missed a desktop control panel in Sol run one. The misses did not reproduce consistently. The controlled standalone trials had valid key events and initial movement in all 16 cases. Scripts depend on adjacent studies. No real votes included.
""",encoding='utf8')
with zipfile.ZipFile('Selection-141.zip','w',8) as z:
 for p in Path('.').iterdir():
  if p.is_file() and p.suffix in ['.py','.json','.md','.js','.html','.png']:z.write(p)
 for f in sorted(out.glob('stage*.html')):
  if 'prior' not in f.stem:z.write(f,'original/'+f.name)
assert not zipfile.ZipFile('Selection-141.zip').testzip()
