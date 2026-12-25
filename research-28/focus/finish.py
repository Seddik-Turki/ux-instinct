from pathlib import Path
import hashlib,zipfile,json,re
root=Path(__file__).resolve().parent.parent
report=root/'focus/REPORT.md'
s=report.read_text(encoding='utf8').split('## Matched comparisons')[0].rstrip()
s+="""

## Matched comparisons

[Visual changes by trial](../Changes.html) · [Raw percentages](drift-summary.json) · [Reversed-model messenger and editor](../cross/model-results.json) · [Other 3D model](../cross/parts-results.json) · [Browser cancellation](../cross/touch.json) · [Fullscreen](fullscreen.json) · [Framing margins](clip-results.json)

In all ten desktop pairs and nine phone pairs, the skill revision changed fewer pixels than the generic revision. At 1280 × 860, median changed area was 0.559% with the skill and 5.646% without. At 390 × 860 the corresponding measurements were 1.509% and 10.995%, rounded. The Astra phone messenger moved more with the skill. The scans count a pixel when any RGB channel changes by more than 16 on a 0–255 scale. These are ten pairs based on four shared drafts. They are neither ten independent applications nor ten user votes. The phone messenger's extra movement highlights why a visual preservation metric is incomplete.

Both models passed the ten messenger checks and six document checks with and without guidance. Each retained both intentional sends after a rapid connection change. In the assembly, both skill revisions kept the stem selected on overview, while both generic revisions cleared it. No measured amber mask reached the border through three sampled rotations. Both skill revisions and both generic revisions passed a browser-dispatched touch cancellation sequence. Only the Astra skill revision supplied the focused F shortcut. It entered and exited fullscreen with controls present. The brief did not require fullscreen.

For the second form revision, the other model automatically created a separate record. The storage and fresh-list tests verified three distinct IDs and three list entries. The text warning check did not detect a conflict warning. The copy did not receive an explicit disambiguating title. The Sol revision offered an identifiable, reopenable copy. Both models' generic revisions lost the other tab’s saved change.

## Review guide

Begin with Review.html. Score each first impression before opening the task. Switch versions or expand either side. Reveal only after recording the two votes. The CSV distinguishes votes entered after reveal. Trial IDs identify the batch, app and reviser. Use Two-tabs.html separately for a simulated shared-store conflict. Changes.html links to the matching generated pair. Offline storage in the review is temporary.

## Checks performed locally

The combined review was tested in Edge at 390 and 1280 CSS pixels. The browser opened each pair and tested display switching, visual and behavior votes, reveal and CSV output. The two-tab test saved two notes in sequence, reopened both sides, verified the expected difference in committed entries and exported a vote. Separate browser tests exercised the real draft, control and skill variants at their recorded widths. Test adaptations included role selectors instead of assuming a particular form input ID. The 2.9 skill was tested after extraction. The research documents are in the skill ZIP under ux-instinct/references.
"""
report.write_text(s,encoding='utf8')
files={'Review.html','Changes.html','focus/Two-tabs.html','focus/REPORT.md','context/UX-Instinct-v2.9.zip','focus/combined-check.json','Compare.html','context/manifest.json','focus/UX-Instinct-v2.8.2.zip','revision/UX-Instinct-v2.8.1.zip'}
for match in re.findall(r'\]\(([^)]+)\)',s):
 f=(report.parent/match).resolve()
 assert f.is_relative_to(root) and f.is_file(),f
 files.add(f.relative_to(root).as_posix())
for folder in ['revision','focus','cross']:
 for name in ['model-results.json','stress-chat.json','form-results.json','drift.json','touch.json','edit-history.json','orphan-results.json']:
  path=root/folder/name
  if path.exists():files.add(folder+'/'+name)
for folder,v in [('revision','2.8.1'),('focus','2.8.2'),('context','2.9')]:
 d=root/folder
 f=d/('UX-Instinct-v'+v+'.zip')
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads((d/'manifest.json').read_text())['archive']
bundle=root/'UX-Instinct-Review-2.9.zip'
with zipfile.ZipFile(bundle,'w') as z:
 for name in sorted(files):
  data=(root/name).read_bytes()
  assert b'C:\\Users\\' not in data and b'01a27d99-' not in data
  z.writestr(zipfile.ZipInfo(name),data,compress_type=zipfile.ZIP_DEFLATED)
 z.writestr(zipfile.ZipInfo('README.txt'),b'Extract this folder first. Open Review.html to compare ten pairs. Try focus/Two-tabs.html for the shared draft conflict. Open Changes.html after voting. See focus/REPORT.md for results and limitations. The newest installable candidate is context/UX-Instinct-v2.9.zip. The generated trials used earlier versions as indicated on reveal.')
with zipfile.ZipFile(bundle) as z:
 assert z.testzip() is None
 for name in files:assert (root/name).read_bytes()==z.read(name)
print(len(files)+1,bundle.stat().st_size,hashlib.sha256(bundle.read_bytes()).hexdigest())
