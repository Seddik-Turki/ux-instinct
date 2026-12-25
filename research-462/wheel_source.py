from study import *
for f in sorted(out.glob('*.html')):
 if sys.argv[1:] and f.stem not in sys.argv[1:]:continue
 s=get(f)
 for x in re.finditer(r'addEventListener\(\s*["\x27]wheel',s):
  print(f.stem,' '.join(s[x.start():x.start()+330].split())[:290])
