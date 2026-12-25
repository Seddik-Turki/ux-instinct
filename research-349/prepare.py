from pathlib import Path
base=Path('../research-346')
def get(f):return (base/f).read_text(encoding='utf8')
def save(f,s):Path(f).write_text(s,encoding='utf8')
src=get('build.py').replace("base=Path('../research-344')","base=Path('../research-346')").replace('197ece78c9353efbc134fc12ee401705c56738ffd7c42020121122f959405b75','126cdf568589d839fb3ee0ea2fd97689dec294183206e4fe4008c8397df66cac').replace('2.17.86','2.17.87').replace('2.17.85','2.17.86').replace('research-344/rotation','research-346/rotation').replace("replace('344','346').replace('342','344')","replace('346','349').replace('344','346')")
save('build.py',src)
s=get('rotation.py.txt')
s=s[:s.index("  cue+=' Scope")] + """  cue+=' Prefix SVG IDs separately from control IDs. Test Enter and Send separately for single-line chat. Respect multiline and IME. When standalone prose and chat coexist, isolate native Undo in one titled srcdoc iframe per field per project. Match styles and Tab order. Check postMessage source. Type both, undo prose only. Save changed drafts only. Keep competing drafts on reopen. Exclude preedit. Send once per revision. Retire sent history even on remote Send. Preserve later edits.'
""" +s[s.index("  if 'outbox'"):]
s=s.replace('Finish the main flow first. Check narrow layouts.', 'Check narrow layouts.').replace('Only the grabbing pointer commits once on release.', 'Only owning pointer commits on release.').replace('Check a short arc in top and oblique views.', 'Test top and oblique arcs.').replace('Follow reply IDs to exact messages and back to the same offset.', 'Follow reply IDs and restore scroll.').replace('Keep picked files per draft. Use a real file picker.', 'Keep files per draft. Use a real file picker.')
save('rotation.py.txt',s)
save('rotation.tests',get('rotation.tests')+"""
 def test_combined_history(self):
  q=__import__('pathlib').Path('../research-347/brief.txt')
  for m in [{'chat'},{'chat','outbox'}]:
   for d in [[],['--thread','--files']]:
    h=route.angular_checks(m,d)
    self.assertLessEqual(len(h),route.LIMIT)
    for term in ['SVG IDs','srcdoc iframe','postMessage source','signed angle','Enter and Send separately']:
     self.assertIn(term,h)
  self.assertNotIn('srcdoc',route.angular_checks({'manipulation'},[]))
""".replace("  q=__import__('pathlib').Path('../research-347/brief.txt')\n",""))

