from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 assert json.loads(data[sub+'/library.json'])==read(root/'candidate/library.json')
 data[sub+'/library.json']=(root/'candidate/library.json').read_bytes()
 data[sub+'/route.py']=(root/'candidate/route.py').read_bytes()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.10 candidate',b'2.17.11 experiment').replace(b'## Recovery after all tabs close',b'''## Reversible version history

Experimental inline guidance for document editors with a chat and saved versions. Save the current note in history before restoring another version. Undo the change in one step. Reopen and check history and the draft. This experimental wording exceeds the previous mixed workspace length target. The earlier release tests are retained to measure compatibility.

## Recovery after all tabs close''')
with zipfile.ZipFile('experiment.zip','w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile('experiment.zip') as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for x,expected in [(prompt('cue'),get(root/'proposed.txt').strip())]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}'/('followup.txt' if i==91 else 'revised.txt' if i==98 else 'proposed.txt')).strip()) for i in (88,89,91,98)]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=x,encoding='utf8').strip()==expected

