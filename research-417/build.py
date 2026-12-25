from pathlib import Path
old=Path('../research-415')
s=(old/'pack.py').read_text()
s=s.replace('research-411','research-415').replace('492255ffb2278ea8c6fd3b8a91295bf7074bcdd767e54f286958d23d699036ce','76cc1abf701f4ceef570e2950281f959dcd87c4d6f583b375100f65978c5d700').replace('research-414/fix','research-415/candidate').replace('2.18.7','2.18.8').replace('2.18.6','2.18.7')
s=s[:s.index('from cases import')]+'from stress import brief,extras\n'+s[s.index('archive='):]
s=s[:s.index("data['test_pose_history")]+"""data['test_pose_budget.py']=('''import unittest
from package import route
class Budget(unittest.TestCase):
 def test_combined(self):
  brief, extras = '''+repr((brief,extras))+'''
  for bits in range(8):
   q=brief.replace('Invent',' '.join(t for i,t in enumerate(extras) if bits & 1<<i)+' Invent')
   s=route.guidance(q,True)
   self.assertLessEqual(len(s),route.LIMIT)
   for token in ['Restore text editions','Arrow keys','Escape','Send once','split','BOTH','Local typing']+[t for i,t in enumerate(['durable','reply IDs','file picker']) if bits & 1<<i]:self.assertIn(token,s)
''').encode()
"""+s[s.index("dest=Path('UX-"):]
Path('pack.py').write_text(s,encoding='utf8')
Path('regress.py').write_text((old/'regress.py').read_text().replace('research-414/fix','research-415/candidate'))
Path('integration.py').write_bytes((old/'integration.py').read_bytes())

