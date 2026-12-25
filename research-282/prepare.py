from pathlib import Path
src=Path('../research-277')
def adapt(file,*pairs):
 s=(src/file).read_text(encoding='utf8').replace('277','282')
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 Path(file).write_text(s,encoding='utf8')
for f in ['live.py','ballot_test.py','responsive.py','visual.html','visual.js']:adapt(f)
adapt('visual_test.py',("version+'-nudge'", "version+('-nudge' if j==side else '-control')"))
adapt('template.py',('Reload during placement','Interrupted keyboard edits'),('Compare two skill revisions. The replay uses true browser reloads.','Compare a continuous hold with a focus interruption. The captured keyboard events come from Edge.'),("s=s.replace('Skill on ','Later revision on ')",""))
adapt('replay.html',('<option value="reload">Interrupted placement</option>', '<option value="interrupt">Lose focus during Right</option>'),('Click a capture to enlarge it. ',''))
adapt('replay.js',("mode==='hold'?null:", "mode!=='reload'?null:"),('let step=0;',"""cues.interrupt=[...cues.hold.slice(0,4),'Third repeat. Keep holding.','Focus a different frame. Release Right there.','Return focus to the scene.',...cues.hold.slice(5)];
let step=0;"""))
steps=['start','move0','move1','move2','move3','away','return','tap','undoTap','undoHold','redoHold','redoTap']
adapt('verify.py',("'reload':pictures", "'interrupt':"+repr(steps)),("Path('275' if arm=='nudge' else '270',name+('-nudge.json' if mode=='reload' else '-nudge.hold'))","Path('.' if mode=='interrupt' else '../research-277','275' if arm=='nudge' else '270',name+'-'+arm+('.json' if mode=='interrupt' else '.hold'))"),('count==240','count==352'))
adapt('compare.py',("hold=read(lab/str(n)", "hold=read(lab.parent/'research-277'/str(n)"),("d.get('valid')", "d.get('setup')"),("('persistent','leak','ok')","('movement','stable','ok')"),("['persistent','leak','ok']","['movement','stable','ok']"),("if arm=='control':continue","if n==270 and arm=='nudge':continue"),("steps=['start','saved','first','preview','returned']", "steps="+repr(steps)),("reload=[d[k] for k in steps],images={'reload'+k:image64(lab/str(n)/(name+'.'+k+'.jpg')) for k in steps}","interrupt=[d[k] for k in steps]"),('Strata · Reload','Strata · Keyboard'),('Move the blue planet. Choose Reopen to check the saved position. In the replay compare the last committed placement with a drag interrupted by reload. Then hold Right, tap it once more and undo twice.', 'Select the blue planet. Hold Right, then tap it once more. Undo twice and redo twice. In the replay check what happens when focus leaves the scene during the hold.'))

