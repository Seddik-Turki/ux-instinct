import unittest,itertools
from package import route
class Pressure(unittest.TestCase):
 def test_reserve_handoff(self):
  base='Build a project workspace to edit a lighting brief and chat with the gaffer. Include an offline switch and use localStorage as the simulated backend. Return standalone HTML. '
  for size,sort,delivery in itertools.product(['','Edit quantities. '],['','Reorder cues using drag handles. '],['','Show an outbox with status. ']):
   q=base+size+sort+delivery
   with self.subTest(q=q):
    h=route.guidance(q,True)
    self.assertLessEqual(len(h),1450)
    for group in ['Design first','Clear on enqueue','Queue before await','retired inputs','focused field','IME','short heights','both drafts selectable','reconnects','Check scripts parse']:
     self.assertIn(group,h)
    self.assertEqual('native number inputs' in h,bool(size))
    if 'sortable' in route.plan(q)[0]:self.assertIn('keyboard moves',h)
    if 'outcome' in route.plan(q)[0]:self.assertIn('Retry per item',h)
 def test_no_implicit_persistence(self):
  base='Create a workspace. Edit a project brief and chat with an artist. Add an offline switch. Use localStorage. Return standalone HTML. '
  for tag in ['Single tab only','Do not store drafts','No outbox','No persistence','No storage']:
   with self.subTest(tag=tag):
    self.assertNotIn('both drafts selectable',route.guidance(base+tag,True))
