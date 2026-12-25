from derive import *
with browser() as b:
 for name in sys.argv[1:] or ['original','guard']:
  point(name)
  for i in [1,2]:
   for mode in modes:trial.run_case(b,key,mode,i)
