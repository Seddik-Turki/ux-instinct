from evidence import *
keys=['stable','clean','step','remote','resume','late','release','alone','reopen']
def differences(n):
 data=[inspect_case(out/(n+'.html'),m)[1] for m in scenarios]
 return [k for k in keys if data[0][k]!=data[1][k]]
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   if differences(n):
    for m in scenarios:run_case(b,n,m,2)
