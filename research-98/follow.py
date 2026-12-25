from study import *
import shutil
fix=root/'fix'
fix.mkdir(exist_ok=True)
shutil.copyfile(root/'candidate/library.json',fix/'library.json')
src=get(root/'candidate/route.py')
point="  moving=r'"
code=r"""  # A constrained physical surface can identify draggable scene content without a noun list.
  spatial=r'(?:drag(?:ging)?|reposition(?:ing)?) (?:[a-z-]+ ){1,5}(?:around|across|along|on|onto|within|over) (?:the |a |an )?(?:[a-z-]+ ){0,2}(?:stage|floor|ground|terrain|platform|deck|tabletop|workbench|grid|ground plane)'
  exclude=r'(?:cameras?|view(?:port)?|orbit|pan|background|empty space|cursor|pointer|mouse|fingers?|canvas|screen|slider|handles?|labels?|scrollbar|timeline|map|to (?:orbit|pan|rotate|zoom))'
  for drag in re.finditer(r'\b'+spatial+r'\b',text):
   context=text[max(0,drag.start()-55):drag.start()]
   if has(exclude,drag[0]) or re.search(r'\b(?:no|never|not|cannot|can.t|without|disable|avoid|omit|prevent|automatically|don.t|disallow|exclude|unable to)\b[^.,;]{0,48}$',context):continue
   include('manipulation')
   include('media')
"""
assert src.count(point)==1
(fix/'route.py').write_text(src.replace(point,code+point))
s=get(root/'study.py').replace("candidate/","fix/").replace("'candidate'","'fix'").replace("proposed.txt","revised.txt").replace("study.py","revised.py").replace("freeze.json","followup.json")
s=s[:s.index('plan=')]+"plan=[(k,m,'revised') for k in tasks for m in models]\n"+s[s.index('def prompt'):]
(root/'revised.py').write_text(s)
import revised
(root/'revised.txt').write_text(subprocess.check_output([sys.executable,'fix/route.py','inline'],input=prompt('stage1'),encoding='utf8'))
(root/'followup.json').write_text(json.dumps(revised.sign(),indent=2))
print(get(root/'revised.txt'))
