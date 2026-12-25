from trial import *
from evidence import inspect_case
n='show2-sol-prior';a='idle';i=1
old=inspect_case(n,a,i)[1]
dest=lab/'capture-pilot';dest.mkdir()
for f in folder.glob(n+'.idle.1.*'):f.rename(dest/f.name)
with browser() as b:run_case(b,n,a,i)
assert inspect_case(n,a,i)[1]==old
print('same measures')
