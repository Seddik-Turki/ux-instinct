from pathlib import Path
s=Path('restore.py').read_text(encoding='utf8')
s=s.replace(" if name=='cue-astra-recoverable':",""" if name.endswith('compact'):
  sol='sol' in name
  click('#moon-versions' if sol else 'button.versionsBtn:visible')
  options=p.locator('#versions-list button' if sol else '#versions button')
  preview=p.locator('#version-preview' if sol else '#preview')
  action='#restore-version' if sol else '#restore'
  fallback=None
  for i in range(options.count()):
   options.nth(i).click()
   if preview.text_content()==original:break
   if p.locator(action).is_enabled() and fallback is None:fallback=i
  else:
   assert fallback is not None
   options.nth(fallback).click()
  click(action)
 elif name=='cue-astra-recoverable':""")
Path('restore.py').write_text(s,encoding='utf8')
p=Path('history.py')
s=p.read_text(encoding='utf8').replace(" raise ValueError(name)",""" if name.endswith('compact'):
  sol='sol' in name
  click('#moon-versions' if sol else 'button.versionsBtn:visible')
  return read_all('#versions-list button' if sol else '#versions button','#version-preview' if sol else '#preview')
 raise ValueError(name)""")
p.write_text(s,encoding='utf8')
