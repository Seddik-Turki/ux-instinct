from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page()
 p.set_default_timeout(4000)
 p.goto('data:text/html,hello')
 p.evaluate('html=>document.body.innerHTML=html','<iframe sandbox="allow-scripts allow-forms" srcdoc="hello"></iframe>')
 p.wait_for_timeout(500)
 print(len(p.frames))
 print(p.frames[-1].evaluate("""()=>{let x=document.createElement('iframe');document.body.append(x);return !!x.contentDocument}"""))
 b.close()


