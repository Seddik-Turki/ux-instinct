from adapt import edit
edit('restore.py'," elif name=='cue-astra-control':",""" elif name=='cue-sol-recoverable':
  click('#history-moon')
  options=p.locator('#versionList button')
  for entry in options.all():
   entry.click()
   if p.locator('#versionPreview').text_content()==original:break
  else:options.first.click()
  click('#restoreVersion')
 elif name=='cue-astra-control':""")
edit('history.py',' raise ValueError(name)',""" if name=='cue-sol-recoverable':
  click('#history-moon')
  return read_all('#versionList button','#versionPreview')
 raise ValueError(name)""")
