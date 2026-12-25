import unittest
from package import route
yes=['revise the client brief in each workspace','edit the casting brief alongside colleagues','write an introduction to the article','revise the sound brief','edit briefs','edit each legal brief','draft a lighting brief','revise their client briefs','update the research brief','rewrite each fashion brief','write the project brief','edit our product design brief','revise a campaign brief','edit the brief','edit their creative briefs','edit the packaging brief','draft a strategy brief','revise the audio mix brief','edit the design brief']
no=['write a brief introduction to the team','write a short intro to the crew','view the design brief','edit a link to the brief','edit the brief title','edit project brief metadata','edit the deadline of the project brief','edit permissions on a brief','revise the status of a brief','edit the file name of the sound brief','edit a brief reminder','draft a brief chat message','write a brief reply','edit the design brief deadline','edit the cost of the client brief','edit the contact on the design brief','write a comment about the project brief','send a message with the design brief','learn to edit the project brief','never edit the design brief','edit the project brief price','edit a review of the design brief','automatically update the design brief','draft a brief forename','edit the brief template','edit the thumbnail for each brief','edit brief colors','edit the notes link to a brief' ]
def check(r,action):
 q='Build an app where people can '+action+' and chat with teammates. Include an offline switch. Use localStorage as the simulated backend.'
 h=r.guidance(q,True)
 assert len(h)<=1450
 return 'Scope undo and redo' in h
class BriefTests(unittest.TestCase):
 def test_edit_brief(self):
  for a in yes:
   with self.subTest(a=a):self.assertTrue(check(route,a))
 def test_other(self):
  for a in no:
   with self.subTest(a=a):self.assertFalse(check(route,a))

