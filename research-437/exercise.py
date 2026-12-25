from run import *
import arrows,vertical,motion,check,secondary,assess,score
def process(b,n,task):
 if task in ['main','both']:
  for m in modes:
   for u in [True,False]:exercise(b,n,m,u)
   try:print(n,m,score.grade(n,m),flush=True)
   except AssertionError as e:print('check grip',n,str(e)[:155],flush=True)
 if task in ['extra','both']:
  for m in groups:check.run(b,n,m)
  for mod in [arrows,vertical]:mod.test(b,n)
  for m in ['escape','blur']:motion.capture(b,n,m)
  if not cfg[n].get('noHistory'):runone(b,n,'boundary')
  print(n,assess.grade(n),secondary.report(n),flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[2:]:process(b,n,sys.argv[1])
