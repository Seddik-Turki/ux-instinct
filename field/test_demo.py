from demo import serve
from playwright.sync_api import sync_playwright
servers=[serve(tag,p) for tag,p in [('original-large',48761),('final-large',48762)]]
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for i in range(2):
   p=b.new_page(viewport=dict(width=390,height=844))
   p.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
   p.goto('http://127.0.0.1:'+str(48761+i)+'/tasks')
   q=p.get_by_placeholder('Filter by title or ID...')
   q.fill('invoice');p.wait_for_timeout(500)
   q.fill('TASK-12345');p.wait_for_timeout(500)
   p.go_back();p.wait_for_timeout(550)
   print(i,p.url,q.input_value(),p.locator('tbody tr').count())
   assert 'invoice' in p.url and q.input_value()==['TASK-12345','invoice'][i]
   p.close()
  b.close()
finally:
 for s in servers:s.shutdown();s.server_close()
