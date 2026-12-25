from pathlib import Path
for file in ['build.py','verify.py']:
 p=Path(file)
 s=p.read_text()
 if file=='build.py':
  s=s.replace(' return data',"""  wide=read(Path(f.stem+'.'+kind+'.repeat'))
  assert wide['draft'] and wide['title'] and wide['accepted']==r['accepted'] and not wide['errors'] and wide['sha']==r['sha']
  data[kind+'Wide']=dict(image=base64.b64encode(Path(f.stem+'.'+kind+'.repeat.900.jpg').read_bytes()).decode(),title=wide['accepted'],extra=wide['900']['extra'])
 return data""").replace('Compare the phone captures','Compare the captures').replace('The phone captures use original apps at 320 × 720.','Original app captures at 320 and 900 pixels. Tap a capture for a larger view.')
 else:
  s=s.replace("in ['words','code']:","in ['words','code','wordsWide','codeWide']:\n     width=900 if mode.endswith('Wide') else 320").replace('p.wait_for_function("()=>','p.wait_for_function("width=>').replace('naturalWidth==320','naturalWidth==width').replace('length==2")','length==2",arg=width)').replace("Path(f'{name}.{mode}.320.jpg')","Path(f'{name}.{mode}.320.jpg' if width==320 else name+'.'+mode[:-4]+'.repeat.900.jpg')")
  s=s.replace('      checks.append','      if j==0 and i==0:\n       p.locator("#shots button").first.click()\n       assert p.locator("#large").is_visible()\n       p.keyboard.press("Escape")\n       assert not p.locator("#large").is_visible()\n      checks.append')
 Path('wide_'+file).write_text(s)

