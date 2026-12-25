from pathlib import Path
root=Path(__file__).resolve().parent
old=root.parent/'research-38'
for n in ['review.py','review.template.html','report.py','report.template.html','report_check.py','verify.py','reopen.py','gallery.py','harness.html','lab.py','extra.py','probe.py','summary.py','pack.py']:
 s=(old/n).read_text(encoding='utf8')
 if n=='review.py':
  s=s[:s.index('tasks={')]+"""tasks={
 'wing':'Compare Enter and modified Enter at different widths. Take Lighting offline and send a cue. Start a note in Sound. Use Reopen, reconnect and check Lighting. Begin a reply in Wardrobe, leave and return.',
 'liner':'Apply the change to the second tape hiss. Undo immediately and redo. Add your own line, allow it to save and use Reopen. Verify the other proposal. The two-tab check runs separately.',
 'kinetic':'Select the red snare in the scene, orbit and fit. Change the width and select the blue tom. Try F twice while focused on the kit. Try another orbit after interrupting a drag.'}
"""+s[s.index('def read(f)'):]
 if n=='pack.py':
  s=s.replace("round_no='40' if (root/'UX-Instinct-v2.13.0.zip').exists() else '38'","round_no='43'")
 if n=='report.py':
  s=s.replace('import supplement','').replace('supplement.render(records)+','')
 if 'template' in n:
  for x in ['ROUND ','Round ','Instinct ','round','ux-instinct-']:
   s=s.replace(x+'38',x+'43')
 if n=='reopen.py':
  s=s.replace('body:has(button)','body:has(button), body:has(canvas), body:has(textarea)')
 if n in ['review.py','review.template.html']:s=s.replace('snapshot-38','snapshot-43').replace('read-storage-38','read-storage-43')
 if not (root/n).exists():(root/n).write_text(s,encoding='utf8')
