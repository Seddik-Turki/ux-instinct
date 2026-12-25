from pathlib import Path
for file in ['compare.py','replay.html','replay.js','ballot_test.py','verify.py','responsive.py']:
 s=Path('../research-254',file).read_text(encoding='utf8').replace('254','255').replace("['shift','steady','narrow','fixed']","['shift','steady','narrow','fixed','cancel','reverse']")
 if file=='compare.py':
  start=s.index('for n,title');end=s.index('    trace={}')
  s=s[:start]+"""for n,title,word in [(255,'Switchyard','pyramid')]:
 for i in (1,):
  for model in ['gpt-6.2-sol']:
   apps=[];probes=[]
   name='offset'
   for arm in ('original','adjusted'):
    f=lab/(arm+'.html')
    meta=read(f.with_suffix('.json'))
    assert sha(f.read_bytes())==meta['output']
    apps.append(render(get(f).replace('</body>',get(lab/'trigger.html')+'</body>')))
"""+s[end:]
  s=s[:s.index('   task=')]+"""   task='In each live preview, click Shift on next drag. Drag the blue pyramid at least 24 pixels. When the park moves down, release. Compare where the pyramid lands. Use Reset shift to repeat.'
"""+s[s.index('   rows.append'):]
  s=s.replace('Rate the design first. Choose A or B at the top to give one park the whole width. The replay uses the original files.','Same design on both sides. Choose Tie for design if both look identical. The extra shift button is for testing.').replace('s=responsive(s)',"s=responsive(s).replace('Skill on ','Adjustment on ')")
 if file=='verify.py':
  s=s.replace('range(4)','range(1)').replace('pairs=4','pairs=1').replace('count==448','count==168').replace("name+'-'+arm","arm").replace("'nudge':'control'","'adjusted':'original'")
 if file=='replay.html':s=s.replace('</select>','<option value="reverse">Page moves up · 2px</option><option value="cancel">Page moves · Escape</option></select>')
 if file=='replay.js':
  s=s.replace("['narrow','fixed','shift','steady']","['narrow','fixed','shift','steady','cancel','reverse']").replace("['shift','narrow'].includes(mode)?","mode==='reverse'?'Move the park up 52 pixels.':['shift','narrow','cancel'].includes(mode)?").replace("'Release the button.'","mode==='cancel'?'Press Escape and release.':'Release the button.'")
 if file=='ballot_test.py':s=Path('../research-246',file).read_text().replace('246','255')
 Path(file).write_text(s,encoding='utf8')
