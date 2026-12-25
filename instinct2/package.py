from pathlib import Path as P
from zipfile import ZipFile,ZIP_DEFLATED
from deck import render,pagecode,mapping
import json
# Portable local mode only needs the Python standard library and this bundle.
server=P('serve.py').read_text(encoding='utf-8-sig')
server=server.replace('from deck import render,mapping,pagecode,verify',"""import json,os
from pathlib import Path as P
os.chdir(P(__file__).resolve().parent)
def verify():pass
def mapping():return json.loads(P('pairs.json').read_text())
def pagecode(uid):return P('apps',uid+'.html').read_text(encoding='utf8')
def render(ports):return P('review.html').read_text(encoding='utf8').replace('PLACEHOLDER_PORT_MAP',json.dumps(ports))""")
with ZipFile('Local-review.zip','w',ZIP_DEFLATED) as z:
 z.writestr('start.py',server.encode())
 z.writestr('pairs.json',json.dumps(mapping()))
 z.writestr('review.html',render({'placeholder':'portable'}).replace('{"placeholder": "portable"}','PLACEHOLDER_PORT_MAP'))
 for uid in {x['id'] for pair in mapping().values() for x in pair}:z.writestr('apps/'+uid+'.html',pagecode(uid))
 z.writestr('README.txt','Extract this folder. Run python start.py with Python 3.10 or newer. Close the terminal to stop the local servers. Use fictional data. Each launch uses temporary loopback ports. No network installation needed. This contains generated code for local evaluation only.')
with ZipFile('Local-review.zip') as z:
 assert z.testzip() is None and len(z.namelist())==76

 assert b'ports=PLACEHOLDER_PORT_MAP,' in z.read('review.html')
print('Local review bundle verified')

