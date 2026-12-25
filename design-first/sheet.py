from review import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 page=b.new_page(viewport={'width':1100,'height':1280})
 page.goto(out.resolve().as_uri()+'/')
 page.set_content('<style>body{margin:0;background:#999}img{vertical-align:top;margin:2px}</style>'+''.join(f'<img width="{546 if size==1280 else 271}" src="{(out/(app+tag+"-"+str(size)+".png")).resolve().as_uri()}">' for size in [1280,390] for app in ['glass-astra','glass-sol'] for tag in ['-before','']))
 page.screenshot(path='viewers.jpg',quality=92)
 b.close()
