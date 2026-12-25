from pathlib import Path
s=Path('../research-134/build.py').read_text()
s=s[:s.index('start=')].replace('research-131','research-134')+r"""src=src.replace(" if not intent(text):return [],'',False,[]",r''' # Disambiguate a person as recipient and an editable record as a single item.
 if has(r'(?:make|build|design|create|implement) (?:a |an |the )?(?:[\w-]+ ){0,3}(?:app|workspace|newsroom|journal|desk|planner|editor)',text):
  text=re.sub(r'\band message (?:the |my |our )?(?:other |fellow )?(?:hikers|volunteers|travelers|riders|collaborators|members|participants|authors|reviewers|contributors|teammates|editors|organizers|students|colleagues)\b','and chat with teammates',text)
  text=re.sub(r'\bedit (?:the )?article text and chat\b','revise the article and chat',text)
  text=re.sub(r'\bfor each batch (?=edit (?:the )?(?:name|title|quantity|instructions|notes)\b)','for each record ',text)
 if not intent(text):return [],'',False,[]''')
src=src.replace("fields=r'instructions?|synopsis", "fields=r'stage directions|subtitles?|instructions?|synopsis")
"""+s[s.index("for n in ['package/route.py'"):s.index(' data[n]=data[n].replace')]+""" data[n]=data[n].replace(b'2.17.24 candidate',b'2.17.25 candidate')
from check import cases as transfer
assert 'test_editor_recipients.py' not in data
data['test_editor_recipients.py']=('''import unittest
from package import route
class Transfer(unittest.TestCase):
 def test_focus(self):
  for want,q in '''+repr(transfer)+''':
   with self.subTest(q=q):
    h=route.guidance(q,True)
    self.assertEqual('focused field' in h and 'sent message' in h,want)
''').encode()
"""+s[s.index("dest="):].replace('2.17.24','2.17.25')
Path('build.py').write_text(s)


