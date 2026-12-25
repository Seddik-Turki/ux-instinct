from pathlib import Path
import shutil
src=Path('../research-388/fix')
dest=Path('candidate')
dest.mkdir(exist_ok=True)
shutil.copyfile(src/'library.json',dest/'library.json')
s=(src/'route.py').read_text(encoding='utf8')
i=s.index('def angular_edit(')
j=s.index('def angular_checks(',i)
a=s[i:j].replace('flaps?|mirrors?',r'flaps?|(?:roof )?vents?|mirrors?').replace('horizontal|vertical|local','horizontal|vertical|rear|front|local')
a=a.replace(' explicit=[',r""" edge=r'(?:(?:the|its|their|an?) )?(?:(?:front|rear|lower|upper|bottom|top|outer|inner|free|leading|trailing) )?(?:edges?|tips?|corners?)'
 explicit=[
  r'tilt(?:s|ing)? '+which+leaf+r' by dragging (?:it|them|'+edge+r')',
  r'drag '+edge+r' of '+which+leaf+r' to (?:tilt it|(?:set|change|adjust) its angle)',
  r'drag '+which+leaf+r' by '+edge+r' to tilt it',""")
(dest/'route.py').write_text(s[:i]+a+s[j:],encoding='utf8')

