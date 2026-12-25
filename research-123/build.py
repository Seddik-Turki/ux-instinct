from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
prev=Path('../research-120')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()
pos=src.index('def writing_with_chat')
src=src[:pos]+Path('structured.txt').read_text()+'\n'+src[pos:]
pos=src.index(" noun=",src.index('def writing_with_chat'))
src=src[:pos]+r""" if has(r'(?:chat|messaging) (?:is )?(?:turned off|off|switched off)',text):return False
 if prose_list(text):return True
 text=re.sub(r'\b(?:article|recipe|document|note|report|chapter|story) (?=title|yield|name|tags?|author|metadata|headline|image|photo|icon)','',text)
"""+src[pos:]
pos=src.index(" if has(r'standalone",src.index('def field_guidance'))
src=src[:pos]+""" if prose_list(text) and not has(r'textareas?',text):
  cue=cue.replace('Edit notes, type a message, then undo notes first. Verify chat and focus stay put. ','').replace('Test browser Undo and Ctrl/Cmd+Z with Shift redo. ','')
  cue+='Use the existing prose field. Type there, then in chat. If both fields are open together, isolate native undo histories. Undo prose, undo chat, then redo each in order separately via browser commands and Ctrl/Cmd+Z with Shift redo. Check focus and both values each time. Keep drafts through recalculation. '
"""+src[pos:]
src=src.replace("has(r'shared scratchpad',msg.lower())","has(r'shared scratchpad|compose memos?',msg.lower())")
# Avoid mistaking an editor brief for a request to produce the underlying prose.
pos=src.index(" if has(r'(?:write|draft|update|create|generate|edit|add)")
src=src[:pos]+r""" editor_ui=has(r'(?:build|create|make) (?:an? |the )?(?:project board|workspace|app|editor)',text) and has(r'(?:team |live )?chat',text) and prose_list(text)
"""+src[pos:].replace("xml) as',text):return False",r"xml) as',re.sub(r'\b(?:edit (?:the )?summary|write (?:a )?tutorial)\b',' ',text) if editor_ui else text):return False",1)
src=src.replace('walkthrough|tutorial|read.only',r'walkthrough|tutorial(?! with an? editable)|read.only')
for n in ['package/route.py' ,'ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.20 candidate',b'2.17.21 candidate').replace(b'## Native history',b'## Editing structured records alongside chat\n\nWhen an edit includes prose among shorter fields, verify that undo stays in the focused editor. Keep drafts intact during unrelated recalculations. Metadata alone does not need this guidance.\n\n## Native history')
data['test_prose_list.py']=('import unittest\nfrom package import route\nclass Prose(unittest.TestCase):\n def test_routing(self):\n  for want,q in '+repr(cases)+':\n   with self.subTest(q=q):\n    h=route.guidance(q,True)\n    self.assertEqual(want,"Scope undo and redo to the focused field" in h)\n    if want:self.assertLessEqual(len(h),1450)\n').encode()
dest='UX-Instinct-v2.17.21-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
rows=run(load(Path('release/package/route.py')),cases)
Path('after.json').write_text(json.dumps(rows,indent=2))
print('misses',[(i,x['topics']) for i,x in enumerate(rows) if x['active']!=x['want']])
def hook(p,q):
 r=subprocess.check_output([sys.executable,str(p),'hook-inline'],input=json.dumps({'prompt':q}),encoding='utf8')
 return json.loads(r)['hookSpecificOutput']['additionalContext']
for study in [108,113,114,119,122]:
 prompt=Path('../research-'+str(study)+'/brief.txt').read_text().strip()
 h=hook(Path('release/package/route.py'),prompt)
 assert hook(Path('release/ux-instinct/scripts/route.py'),prompt)==h
 if study==122:
  assert 'isolate native undo' in h and len(h)<=1450
  Path('revised.txt').write_text(h)
 else:assert hook(prev/'release/package/route.py',prompt)==h,study
 print(study,len(h))


