from pathlib import Path
import sys,json,hashlib,tempfile,zipfile,subprocess
root=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
archive=root.parent/'research-59/UX-Instinct-v2.14.1-experiment.zip'
assert sha(archive.read_bytes())=='8e361e636732461b222a22539b91877d08cc8fdb9190f6950a2103845a68da6d'
with zipfile.ZipFile(archive) as z:files={k:z.read(k) for k in z.namelist()}
guide=(root.parent/'research-60/map.txt').read_text(encoding='utf8').strip()
assert sha((root.parent/'research-60/map.txt').read_bytes())==json.loads((root.parent/'research-60/freeze.json').read_text())['map.txt']
cue="""For reentry into a writing task or non-sensitive form, remember the active field and selection range with its draft. On return, offer a contextual Continue action or restore the range on intentional keyboard entry into that field. Keep focus still on page load. Honor an explicit pointer placement. Clamp the range after changes. Clear it with the draft after successful completion. Check a caret in the middle of the second field."""
agent="""## UX Instinct

Apply only when creating or changing an interactive web UI. Follow the brief, existing design and design skill first. Establish the screen and primary flow before the interaction pass. Keep ordinary screens free of extra controls and instructions.

"""+guide+"""

Select up to three IDs that describe the actual task. If the local skill is installed, load just those cards with one command from the project root, replacing IDS with the chosen space-separated IDs.

    python .agents/skills/ux-instinct/scripts/route.py checks IDS

For a 3D viewer include media when relevant and append --scene. If the action falls outside the map, use the installed skill's preview instead. If commands are unavailable, reason through the primary action and its most likely interruption. Avoid duplicate loads when a hook provides a command.

"""+cue+"""

Verify the app starts and its main action works. Check the interrupted state at narrow and wide sizes. Compare both with the original draft. Do not add diagnostics to the user interface.
"""
files['PROJECT-GUIDE.md']=agent.encode()
s=(root.parent/'research-61/candidate/ux-instinct/SKILL.md').read_text(encoding='utf8')
assert guide in s
s=s.replace('Trace what a user',cue+'\n\nTrace what a user')
files['ux-instinct/SKILL.md']=s.encode()
for k in ['package/library.json','ux-instinct/scripts/library.json']:
 entries=json.loads(files[k])
 c=next(e for e in entries if e['id']=='reentry')
 assert 'extra' not in c
 c['extra']='For a non-sensitive draft, save the field and range. Resume on intent without stealing focus at load or overriding a click. Clamp stale offsets and clear on success.'
 files[k]=(json.dumps(entries,ensure_ascii=False,indent=2)+'\n').encode()
assert files['package/library.json']==files['ux-instinct/scripts/library.json']
for k in ['README.md','INSTALL.md']:
 s=files[k].decode().split('## English routing preview')[0].rstrip().replace('2.14.1 routing experiment','2.15.0 preview').replace('2.14.0 preserves','This version preserves')
 files[k]=(s+"""

## Project instructions and topic selection

The portable skill includes a short action map. It lets the coding agent select up to three focused checks using the task and actual UI. The optional project hook still uses local English rules. It does not call a model. The hook alone cannot supply the new project instructions.

For an opt-in project setup, put the ux-instinct directory in .agents/skills and review [the project guide](PROJECT-GUIDE.md). Merge its section into the project's AGENTS.md once if you want it in normal project context. Keep any existing instructions. To remove the guide, remove only that section. The installer leaves AGENTS.md alone.

The guide uses existing agent context and needs no classifier service. Tool availability and automatic discovery vary by host. If a task has no relevant interaction, skip the pass.

The extra recovery check is for drafts eligible to persist. On a shared device follow the product's storage and privacy requirements. Do not persist secrets, passwords, one-time codes or payment details.

## Evidence for this preview

A standalone topic map handled the tested phrasings when models were explicitly asked to classify them. Two synthetic workshop runs with project instructions returned to the saved caret after an intentional action. Those studies tested separate components. The combined package has local tests only. Earlier full-app results used 2.14.0. No visual preference is inferred.
""").encode()
files['test_guide.py']=b"""import unittest,sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'package'))
import route
class Guide(unittest.TestCase):
 def test_selected_actions(self):
  guide=(root/'PROJECT-GUIDE.md').read_text(encoding='utf8')
  ids=[line.split(' = ')[0] for line in guide.splitlines() if ' = ' in line]
  self.assertEqual(len(set(ids)),22)
  for key in ids:self.assertIn(key,route.render([key])[0])
  self.assertNotIn('UXCHECKS',guide)
  for key in ['ux-instinct/SKILL.md','PROJECT-GUIDE.md']:
   self.assertIn('Keep focus still on page load',(root/key).read_text(encoding='utf8'))
  ids,body=route.render(['reentry','edits','submit'])
  self.assertIn('reentry',ids)
  self.assertIn('field and range',body)
  self.assertLessEqual(len(body),1450)
"""
dest=root/'UX-Instinct-v2.15.0-preview.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):
  z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(dest) as z:
  assert z.testzip() is None
  z.extractall(tmp)
  z.extractall(root/'release')
 for cwd,args in [(tmp,['-m','unittest','discover']),(root,['coverage.py']),(root,['integration.py',str(dest)])]:
  subprocess.run([sys.executable,'-X','utf8',*args],cwd=cwd,check=True)
(root/'manifest.json').write_text(json.dumps(dict(archive=sha(dest.read_bytes()),files={k:sha(v) for k,v in files.items()}),indent=2))
print(dest.name,dest.stat().st_size,sha(dest.read_bytes()))
