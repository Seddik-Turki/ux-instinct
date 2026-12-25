from pathlib import Path
s=Path('../research-310/component.py').read_text(encoding='utf8')
m=s[s.index('measure='):s.index('if __name__')]
s=Path('../research-310/test.py').read_text(encoding='utf8')
m+=s[s.index('labels='):s.index('def control')]+s[s.index('def coords'):s.index('def focus')]
Path('pixels.py').write_text('from common import *\n'+m.replace('poppy','staircase').replace('iris','column').replace('honey','bench').replace('>145','>94').replace('<=145','<=94'),encoding='utf8')
