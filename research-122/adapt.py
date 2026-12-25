from study import *
prev=root.parent/'research-121'
for n in ['compare.py','ballot_test.py','live.py','check_sequence.py','replay.html','replay.js']:
 s=get(prev/n).replace('121','122').replace('Folklore','Culture Club').replace('Some previews use a compatibility adapter for nested fields.','Reopen simulates a new session in the selected panel.')
 s=s.replace("['Review','Revision']","['Review']").replace("[('Review','control'),('Revision','prior')]","[('Review','control')]").replace('==320','==160')
 if n in ['replay.js','replay.html','compare.py']:
  s=s.replace('notes','method').replace('Notes start','Method start').replace('Switch episodes','Change the yield. Switch recipes')
 Path(n).write_text(s,encoding='utf8')
Path('preview.py').write_text('from common import *\ndef preview(f):return render(get(f))\n')
Path('selectors.json').write_text('{}')

