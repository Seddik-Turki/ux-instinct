from bounds import *
styles=[
'header{display:flex;flex-wrap:wrap;justify-content:space-between;column-gap:6px}header .account{margin-left:auto;height:auto;min-height:44px}#productions{order:3;flex-basis:100%;min-width:0}#productions button{min-width:0;white-space:normal;padding-inline:1px}',
'#mq-project-tabs .project{white-space:normal;min-width:0}.viewer-head{flex-wrap:wrap}.angle-head{flex-wrap:wrap}',
'.section-head{flex-wrap:wrap}.note{overflow-wrap:anywhere}',
'.header-inner{display:flex;flex-wrap:wrap;justify-content:space-between}.header-inner .account{margin-left:auto;white-space:normal;flex-shrink:1}.header-inner .projects{order:3;min-width:0;grid-template-columns:repeat(3,minmax(0,1fr))}.projects .project{white-space:normal}'
]
def patch(f):return '@media(max-width:'+('375' if f.stem==names[0] else '349')+'px){'+styles[names.index(f.stem)]+'}'
if __name__=='__main__':
 with browser() as b:
  for f,p,errors in each(b):
   p.add_style_tag(content=spacing+patch(f));p.wait_for_timeout(400)
   print(f.stem,p.evaluate(geometry),flush=True)
   p.screenshot(path=f.stem+'.jpg')


