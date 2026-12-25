import check
from check import *
check.store=here/'mixed';check.store.mkdir(exist_ok=True)
with browser() as b:
 for n in cfg:run(b,n,'mixed')
