import sys
from pathlib import Path
sys.argv=['test.py','232']
s=Path('../research-237/language.py').read_text(encoding='utf8')
s=s.replace("folder=lab/str(n)","folder=lab/'paragraphChecks'").replace("for name in cfg:","for name in ['show1-sol-nudge','show2-astra-nudge']:").replace("f=out/(name+'.html')","f=lab/'paragraphs'/(name+'.html')").replace("matches(f)['output']","sha(f.read_bytes())")
exec(s)
