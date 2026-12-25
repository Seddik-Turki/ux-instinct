from pathlib import Path
old=Path('../research-137/build.py').read_text()
s=old[:old.index('src=src.replace')].replace('research-134','research-137')+r"""import re
src=re.sub(r"^  text=re.sub\(r'.*?for each batch .*?$",'',src,flags=re.M)
src=src.replace(" if not intent(text):return [],'',False,[]",r''' # A single named batch is a record. Keep separate bulk verbs and selected-row actions.
 text=re.sub(r'\b(?:for|in) each batch (?=edit (?:the )?(?:name|title|quantity|instructions|notes)\b)(?![^.!?]{0,80}\bselected\b)','for each record ',text)
 if not intent(text):return [],'',False,[]''')
place=src.index(" if has(r'(?:marketing|landing|promotional)",src.index('def writing_with_chat'))
src=src[:place]+r''' # Artwork requested inside an interactive product should not silence editor checks.
 text=re.sub(r'\b(?:include|add|show|display) (?:an? |the )?(?:[\w-]+ ){0,3}illustration(?= (?:for each|beside|next to|alongside|per) |[.,;!]|$)','include artwork',text)
'''+src[place:]
"""+old[old.index("for n in ['package/route.py'"):old.index("assert 'test_editor")].replace('2.17.25','2.17.26').replace('2.17.24','2.17.25')+"""assert 'test_illustrated_records.py' not in data
data['test_illustrated_records.py']=('''import unittest
from package import route
class IllustratedRecords(unittest.TestCase):
 def test_combined(self):
  for pair,bulk,q in '''+repr(transfer)+''':
   with self.subTest(q=q):
    h=route.guidance(q,True)
    self.assertEqual('focused field' in h and 'sent message' in h,pair)
    self.assertEqual('bulk' in route.select(q)[0],bulk)
''').encode()
"""+old[old.index("dest="):].replace('2.17.25','2.17.26')
Path('build.py').write_text(s)

