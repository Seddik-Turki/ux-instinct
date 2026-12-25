from check import *
import arrows,motion
with browser() as b:
 for n in sys.argv[1:] or cfg:
  arrows.test(b,n)
  for m in ['escape','blur']:motion.capture(b,n,m)
  if n!='show2-sol-control':runone(b,n,'boundary')



