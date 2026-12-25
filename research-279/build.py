from pathlib import Path
import hashlib,zipfile
src=next(Path('../research-274').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='25d1d9744f628bd9b76a54eae354df88eb39cd9d8b7987a0e3c4d69770d6e44d'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.64 candidate',b'2.17.65 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a='def prose_list(text):'
 assert s.count(a)==1
 s=s.replace(a,r"""def prose_list(text):
 # Match the text itself, not a date, title, link, schedule or other attribute.
 if re.search(r'\b(?:edit(?:able|ing)?|revis(?:e|ing)|draft(?:ing)?|writ(?:e|ing)|update|rewrite) (?:(?:a|an|the|each|our|their|its) )?(?:(?:[a-z-]+) ){0,2}(?:briefings?|handovers?|bulletins?|announcements?)(?=$|[.,;!?]| (?:and|or|with|in|for|while|alongside|using|on|from|through)\b)',text) and not has(r'(?:without|never|do not|cannot|not allowed to|disable|no) (?:edit(?:able|ing)?|revis(?:e|ing)|draft(?:ing)?|writ(?:e|ing)|update|rewrite)|(?:edit|update|revise) (?:the )?(?:links?|tags?|images?|icons?|titles?|dates?|covers?|messages?)',text):
  return True""")
 a='  mixed=not detail and not scene and mixed_history(msg,ids)'
 assert s.count(a)==1
 s=s.replace(a,r"""  # A display-only chart can coexist with the two working text fields.
  if 'charts' in ids and not detail and not scene and not has(r'drill[- ]?down|interactive|chart (?:builder|editor|designer|controls?)|zoom(?:able)?|brush|draggable|filter(?:s|ing)?|editable (?:[a-z-]+ ){0,2}charts?|(?:configure|edit|build|draw|export|customize) (?:the |a )?(?:[a-z-]+ ){0,2}charts?',msg.lower()):
   writing_ids=[i for i in ids if i!='charts']
   if writing_with_chat(msg,writing_ids):
    base=field_guidance(msg,writing_ids,STAGE.split('Then, before finishing, load local interaction checks')[0])
    note=' Label chart axes and units. Keep values readable without hover.'
    if len(base+note)<=LIMIT:return base+note
  """+a.lstrip())
 a=" editor_ui=has("
 assert s.count(a)==1
 s=s.replace(a,r""" # Distinguish a report inside the requested app from a request to write a report.
 if has(r'(?:build|create|make|design) (?:an? |the )?(?:[\w-]+ ){0,3}(?:desk|workspace|app|dashboard|editor|board)',text) and has(r'(?:edit|write|draft) (?:a |the )?report and (?:message|chat with) (?:the |our |a )?[\w-]+',text):
  text=re.sub(r'\b((?:edit|write|draft) (?:a |the )?)report(?= and (?:message|chat with) )',r'\1project report',text)
"""+a)
 data[k]=s.encode()
data['test_briefing_chart.py']=b"""from package import route
import unittest
class Briefing(unittest.TestCase):
 def test_chart(self):
  q='Create a dispatch desk. Revise the visitor briefing and message the guide. Include a tide chart and offline switch. Use localStorage as the simulated backend.'
  h=route.guidance(q,True)
  for part in ['focused field','chart','Queue once','Save only changed fields']:self.assertIn(part,h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('focused field',route.guidance(q.replace('briefing','briefing title'),True))
 def test_report(self):
  self.assertFalse(route.guidance('Write a report about chat in a booking app.',True))
"""
dest='UX-Instinct-v2.17.65-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(Path(dest).read_bytes()).hexdigest())
