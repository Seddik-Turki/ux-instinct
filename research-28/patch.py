"""Create the 2.8.1 candidate from the frozen pilot package."""
import json,hashlib,zipfile
from pathlib import Path
p=Path(__file__).resolve().parent
rev=p/'revision'
out=rev/'release'
archive=p/'UX-Instinct-v2.8.zip'
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='616bed43c880785f29046bc2117bda11ddd51ed26cb2fda1fb5c68b2471ebc67'
with zipfile.ZipFile(archive) as z:z.extractall(out)
for folder in (out/'package',out/'ux-instinct/scripts'):
 f=folder/'library.json'
 data=json.loads(f.read_text(encoding='utf8'))
 by={x['id']:x for x in data}
 by['outbox']['text']='Deliver once on a normal reconnect. Bind each send and receipt to the original room, bubble and operation ID. Keep newer drafts. Only in tests, lose a receipt after acceptance and retry. Reconcile before resending. If uncertain, say so.'
 f.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 f=folder/'route.py'
 s=f.read_text(encoding='utf8')
 s=s.replace('Run the app, test the action and a conflict, then compare the screen.', 'Check success first. Simulate failures only in tests, never in the default flow. Compare the screen.')
 s=s.replace(" if active & {'correction'",r""" if 'reviewedits' in active and not has(r'autocomplete|typeahead|combobox|(?:search|query|address|recipient|mention) suggestions?',text):
  hits=[h for h in hits if h[3]!='suggestions']
 if active & {'correction'""")
 f.write_text(s,encoding='utf8')
for name in ('INSTALL.md','SOURCES.md','ux-instinct/SKILL.md','ux-instinct/references/reentry.md'):
 f=out/name
 s=f.read_text(encoding='utf8').replace('v2.8 design-first','v2.8.1 design-first')
 if name.endswith('SKILL.md'):
  s=s.replace('Try the intended action and one conflicting context with synthetic data.', 'Verify the ordinary success path first. Exercise one conflicting context with synthetic data in an isolated test. Keep injected errors, delays and diagnostic controls out of the shipped flow unless explicitly requested.')
 if name.endswith('reentry.md'):
  s=s.replace('Simulate a timeout after the server accepted a send.', 'Confirm routine delivery succeeds without manual retry. In an isolated test only, simulate a timeout after the server accepted a send.')
 if name=='INSTALL.md':
  s+='\n## 2.8.1 pilot follow-up\n\nThe messenger pilot exposed artificial delivery failures. The selector now specifies normal delivery first and keeps injected faults in tests. Document suggestions no longer imply autocomplete on their own. This wording has local regression coverage. A fresh model trial is still needed.\n'
 f.write_text(s,encoding='utf8')
s=(p/'build.py').read_text().replace("root/'reentry.template.md'","root.parent/'reentry.template.md'").replace("root/'locators.json'","root.parent/'locators.json'").replace("root.parent/'collection","root.parent.parent/'collection").replace('v2.8.zip','v2.8.1.zip')
s=s.replace("assert (release/'ux-instinct/references/reentry.md')","evidence=evidence.replace('Simulate a timeout after the server accepted a send.', 'Confirm routine delivery succeeds without manual retry. In an isolated test only, simulate a timeout after the server accepted a send.')\nassert (release/'ux-instinct/references/reentry.md')")
(rev/'build.py').write_text(s,encoding='utf8')
f=out/'test_reentry.py'
s=f.read_text(encoding='utf8').replace(' def test_mixed(self):',""" def test_normal_delivery(self):
  q='Build a group messenger that works offline with a message outbox.'
  keys,body=route.select(q)
  self.assertIn('outbox',keys)
  self.assertIn('Deliver once on a normal reconnect',body)
  self.assertIn('only in tests',body)
  self.assertLessEqual(len(body),1450)
 def test_document_suggestions(self):
  q='Build a manuscript editor with inline suggestions.'
  self.assertNotIn('suggestions',route.select(q)[0])
  self.assertIn('reviewedits',route.select(q)[0])
  self.assertIn('suggestions',route.select(q+' Include a recipient combobox.')[0])
 def test_mixed(self):""")
f.write_text(s,encoding='utf8')
