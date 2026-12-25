from pathlib import Path
import sys,json
for n in sys.argv[1:]:
 print(n)
 data=json.loads(Path('survey/'+n+'.json').read_text())['1280'];print(data['errors'])
 for i,(_,els) in enumerate(data['frames']):
  bits=[]
  for a,id,c,title,ph,label,t in els:
   if a in ['svg','SVG']:continue
   bits.append(a.lower()+'#'+id+'.'+(c if type(c)==str else '')+':'+(label or title or ph or t or '')[:20].replace(chr(10),' '))
  if bits:print(i,' '.join(bits)[:980])
 for line in Path('outputs/'+n+'.html').read_text(encoding='utf8').splitlines():
  if any(x in line for x in ['role="log"','id="messages"','class="thread"','class="messages"','type="range"']):print(line.strip()[:122])

