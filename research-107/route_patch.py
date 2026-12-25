from pathlib import Path
s=Path('final_bundle.py').read_text(encoding='utf8')
idx=s.index('for doc in')
s=s[:idx]+r''' route=data[sub+'/route.py'].decode()
 prefix="     if re.search(r'"+r"\b(?:saved versions|version history|earlier versions)\b"+"',msg,re.I) and not re.search("
 assert route.count(prefix)==1
 route=route.replace(prefix,"     if not re.search(")
 marker="|cannot restore|versions? (?:for )?(?:viewing|preview) only)"
 assert route.count(marker)==1
 route=route.replace(marker,r"|cannot (?:be )?restor\w*|(?:history|versions?) (?:is |are )?(?:for )?(?:viewing|preview|reference|inspection) only|only (?:allow )?(?:view|preview|inspect)\w* (?:older |prior |earlier |saved |the )?(?:versions?|history)|(?:do not|don't|never|without|no|avoid|exclude|omit) (?:add |include |offer |implement |show |provide |create |support )?(?:a |the |any )?(?:restore|restoring|revert|rollback|roll back)\w*)".replace("don't",r"don.t"))
 data[sub+'/route.py']=route.encode()
''' +s[idx:]
s=s.replace("dest='UX-Instinct",'''data['test_history_phrasings.py']=("""import unittest
from package import route
q="""+repr(prompt('cue'))+"""
class VersionRouting(unittest.TestCase):
 def test_positive(self):
  for phrase in ('edit history','earlier drafts','previous versions','revision history','past drafts','dated history','saved revisions','past versions'):
   self.assertIn('Archive current notes',route.guidance(q.replace('saved versions',phrase),True))
 def test_read_only(self):
  for sentence in ('Do not add a restore button.','History is for reference only.','The versions are immutable and cannot be restored.','Only allow previewing older versions.'):
   self.assertNotIn('Archive current notes',route.guidance(q+' '+sentence,True))
""").encode()
dest='UX-Instinct''')
Path('routed_bundle.py').write_text(s,encoding='utf8')
