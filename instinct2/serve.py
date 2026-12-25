"""Optional full browser history and persistent storage. No non-loopback interfaces."""
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from threading import Thread
import webbrowser,sys
from deck import render,mapping,pagecode,verify
def start(html):
 payload=html.encode('utf8')
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*a):pass
  def do_GET(self):
   if self.headers.get('Host')!=f'127.0.0.1:{self.server.server_port}':self.send_error(403);return
   self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(payload)));self.end_headers();self.wfile.write(payload)
 server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
 Thread(target=server.serve_forever,daemon=True).start()
 return f'http://127.0.0.1:{server.server_port}/'
if __name__=='__main__':
 import time
 verify()
 ports={}
 for pair in mapping().values():
  for x in pair:
   uid=x['id']
   if uid in ports:continue
   ports[uid]=start(pagecode(uid).replace('<script>',"""<script>if(location.hash==='#reset'){localStorage.clear();sessionStorage.clear();history.replaceState(null,'','/')}""",1))
 url=start(render(ports));print(url,flush=True)
 if '--quiet' not in sys.argv:webbrowser.open(url)
 try:
  while True:time.sleep(60)
 except KeyboardInterrupt:pass
