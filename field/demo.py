"""Serve both locally built dashboards for interactive exploration. No analytics or proxy."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote,urlsplit
import threading,mimetypes,time
base=Path(__file__).resolve().parent
def serve(tag,port):
 root=(base/'dashboard'/('dist-'+tag)).resolve()
 assert (root/'index.html').exists()
 class Handler(BaseHTTPRequestHandler):
  def do_GET(self):
   if self.headers.get('Host')!='127.0.0.1:'+str(port):self.send_error(403);return
   resource=unquote(urlsplit(self.path).path).lstrip('/')
   if resource=='inter.woff2':
    data=(base/'hosts/inter.woff2').read_bytes()
    typ='font/woff2'
   else:
    p=(root/resource).resolve()
    if p!=root and root not in p.parents:self.send_error(404);return
    if not p.is_file():p=root/'index.html'
    typ={'.js':'application/javascript','.css':'text/css','.html':'text/html'}.get(p.suffix,mimetypes.guess_type(str(p))[0] or 'application/octet-stream')
    data=p.read_bytes()
    if p.name=='index.html':data=data.replace(b'</head>',b"<style>@font-face{font-family:Inter;font-weight:100 900;src:url('/inter.woff2') format('woff2')}</style></head>")
   self.send_response(200)
   self.send_header('Content-Type',typ)
   self.send_header('Content-Length',str(len(data)))
   self.send_header('Content-Security-Policy',"default-src 'self';connect-src 'self';img-src 'self' data:;font-src 'self';style-src 'self' 'unsafe-inline';script-src 'self' 'unsafe-inline';form-action 'self';frame-ancestors 'none'")
   self.end_headers()
   self.wfile.write(data)
  def log_message(self,*args):pass
 server=ThreadingHTTPServer(('127.0.0.1',port),Handler)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 print(tag,'http://127.0.0.1:'+str(port)+'/tasks',flush=True)
 return server
if __name__=='__main__':
 servers=[serve(tag,port) for tag,port in [('original-large',48761),('final-large',48762)]]
 try:
  while True:time.sleep(5)
 except KeyboardInterrupt:
  for s in servers:s.shutdown();s.server_close()
