from package import route
import unittest
positive=['change the track order','adjust the running order','set the order of scenes','change the order of the tracks','move panels up and down','move a chapter earlier or later','set the episode sequence','edit the sequence of lessons','move the slides up or down','customize the section order']
negative=['track order status','change the order number','change the track order automatically','set the track order by duration','review the track order','cannot change the track order','do not change the order of scenes','show how to move tracks up and down','never adjust the running order','sort by artist','change the order of payments','track order history']
class ManualOrder(unittest.TestCase):
 def test_scope(self):
  for w in positive+negative:
   q='Build an app to edit liner notes and chat with the artist. Users can '+w+'. Include a message outbox and offline switch. Use localStorage. Standalone HTML.'
   self.assertEqual(route.manual_sequence(q.lower()),w in positive,w)
   h=route.guidance(q,True)
   self.assertEqual('keyboard moves' in h,w in positive,w)
   self.assertLessEqual(len(h),1450,w)
 def test_exclusions(self):
  for q in ['Write unit tests to change the track order','Explain how to set the episode sequence','Track order status for my keyboard']:
   self.assertNotIn('keyboard moves',route.guidance(q,True))
