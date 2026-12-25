from pathlib import Path
import sys,json,re
for f in sorted(Path('outputs').glob('*.scout')):
 if len(sys.argv)>1 and not any(a in f.stem for a in sys.argv[1:]):continue
 d=json.loads(f.read_text())
 print(f.stem,d.get('issue'))
 if 'top' in d:
  t=d['top']
  print(t['bounds'],t['blue'],t['degrees'][:6],[(i[0],i[2]) for i in t['inputs'] if i[1]=='range'])
 a=json.loads(f.with_suffix('.1280').read_text())
 print([(i[0],i[1] or i[2],i[3] or i[4][:14]) for i in a['controls'] if i[0] in ('TEXTAREA','IFRAME','DIV') or re.search(r'send|brief|message|top|edit',str(i),re.I)])
 for x in re.findall(r'<(?:textarea|form|button|div|input|article|ul)\b[^>]*>',f.with_suffix('.html').read_text(encoding='utf8')):
  if re.search('role="log"|id="messages"|type="submit"|contenteditable|<textarea|id="(chat|thread|conversation|brief)"',x,re.I):print(x[:79])
