from pathlib import Path
import re,sys
for f in Path('outputs').glob('*.html'):
 if len(sys.argv)>1 and not any(k in f.stem for k in sys.argv[1:]):continue
 print(f.stem)
 s=f.read_text(encoding='utf8')
 for t in re.findall(r'<(?:button|input|textarea|select|div|ul|section|article|form|main|p|aside|nav|label|iframe)\b[^>]*>',s):
  if re.search(r'chat|messag|send|script|play|thread|log\b|offline|online|network|toggle|composer|connect|textarea|input|select\b|contenteditable|submit|tab\b|draft',t,re.I) and not re.search('svg',t):
   print(t[:118])
