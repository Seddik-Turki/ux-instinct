from study import *
from concurrent.futures import ThreadPoolExecutor
path=root/'freeze.json'
with path.open('x') as h:h.write(json.dumps(sign(),indent=2))
with ThreadPoolExecutor(4) as pool:
 jobs=[pool.submit(generate,*args) for args in plan]
 for j in jobs:j.result()
