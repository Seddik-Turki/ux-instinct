from pathlib import Path
import hashlib,zipfile
src=Path('../research-482/UX-Instinct-v2.18.26-candidate.zip')
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(src.read_bytes())=='2ce0e7fc86941ed321a1bb7e4d492b3935abaf84e75d169ce117fdaeb0e031b9'
with zipfile.ZipFile(src) as z:plain={k:z.read(k) for k in z.namelist()}
data=plain.copy()
ref='ux-instinct/references/commands.md'
s=plain[ref].decode()
a='Open the same project twice before typing.'
b='Test a held press with an idle peer, then with a peer replacing the draft.'
assert s.count(a)==s.count(b)==1
lines=s.splitlines()
for i,line in enumerate(lines):
 if line.startswith(a):
  lines[i]="""Open two tabs before typing. In the first, edit one field. In the second, change another field before Undo in the first tab. Redo and reopen. Repeat with the second edit between Undo and Redo. Close the tabs in each order. Compare both complete texts. A correct screen can hide a stale save on page exit.

For independent parts, hold an arrow through several repeats and release. Adjust another part in the second tab. One local Undo should reverse the held movement and preserve the other part. Redo and reopen. Check both values. Use existing controls."""
 if line.startswith(b):
  lines[i]="""Test an idle tab visit and a draft replacement during a held press. If a valid click returns to Send with the same destination and revision, expect one copy unless focus loss intentionally cancels the action. Never send on focus return alone. Respect cancellation and release outside. Where supported, match pointer identity. Keep keyboard activation independent.

After a replacement, check for zero sends and the latest draft on reopening. A fresh click should send it once. Repeat ordinary click, Space and Enter on the button. Check the sent text as well as the count."""
data[ref]=('\n'.join(lines)+'\n').encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.26 candidate',b'2.18.27 candidate')
dest=Path('UX-Instinct-v2.18.27-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None and set(z.namelist())==set(plain)
 diffs=[k for k,v in plain.items() if z.read(k)!=v]
 assert ref in diffs and set(diffs)<={ref,'README.md','INSTALL.md'}
 z.extractall('release')
print(sha(dest.read_bytes()),diffs)

