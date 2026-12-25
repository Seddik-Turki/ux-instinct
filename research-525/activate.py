import sys,time,os
sys.path.insert(0,'../review-hub')
import server
from http.server import ThreadingHTTPServer
print(os.getpid(),flush=True)
entries=server.discover()
assert all(str(i)+'/Review' in entries for i in [518,519,522])
assert all(not ('apps' in r or 'samples' in r) for _,records,_ in entries.values() for r in records)
print('Ready',len(entries),flush=True)
for trial in range(600):
 try:
  srv=ThreadingHTTPServer(('127.0.0.1',server.PORT),server.Handler)
  break
 except OSError as e:
  if e.winerror not in (10048,10013):raise
  time.sleep(.2)
else:raise TimeoutError()
with srv:
 srv.host='127.0.0.1:'+str(server.PORT)
 srv.entries=entries
 print('Running',flush=True)
 srv.serve_forever()
