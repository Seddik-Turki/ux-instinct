from pathlib import Path
src=Path('../research-51')
def copy(f):
 s=(src/f).read_text(encoding='utf8')
 for tag in ('Round ','ux-instinct-','round','snapshot-','read-storage-'):
  s=s.replace(tag+'51',tag+'58')
 if f=='review.py':
  s=s[:s.index('tasks={')]+"""tasks={
 'press':'Type different edits in two chapters. Check their history. Use Reopen and verify that both edits are in the right chapter. Reopen simulates saved local storage. Multi-tab tests are separate.',
 'sound':'Start a draft in Booth. Search for copper across all channels, open the Archive match and try returning to the same results. Return to Booth and check your unsent draft, then try Reopen.',
 'stage':'Select and move the red chair, then rotate it. Change your viewing angle. Reset the camera if available. Check that only the chair moved. Start a drag and switch windows, then return and move the pointer without clicking.'}
"""+s[s.index('def read('):]
  s=s.replace("label=app.title()", "label=dict(press='Quire',sound='Soundings',stage='Blocking')[app]")
 if f=='gallery.py':s=s[:s.index('tasks=')]
 Path(f).write_text(s,encoding='utf8')
for f in ['review.py','review.template.html','gallery.py','verify.py']:copy(f)
