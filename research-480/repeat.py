from evidence import *
with browser() as b:
 for n in sys.argv[1:] or cfg:
  if needs(n):run_case(b,n,'change',2)
