from interrupt import *
def run(p,n,mode,d):
 def edit(k):
  t=field(p,n,k);t.click();return t
 t=edit('note')
 a=value(t)
 write(p,t,'Elm 596 ')
 assert value(t)=='Elm 596 '+a
 if mode!='direct':
  chat=edit('chat')
  if mode in ('typed','browser'):write(p,chat,'Fox 225')
  t=edit('note')
 d['before']=value(t)[:10]
 d['focus']=focus(p)
 if mode=='browser':
  d['executed']=t.evaluate("e=>e.ownerDocument.execCommand('undo')")
 else:p.keyboard.press('Control+z')
 p.wait_for_timeout(230)
 d['restored']=value(t)==a
 d['marker']=value(t).startswith('Elm 596 ')
 if mode in ('typed','browser'):d['chat']=value(edit('chat'))=='Fox 225'
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('*.html')):
   n=f.stem
   if len(sys.argv)>1 and not any(k in n for k in sys.argv[1:]):continue
   for mode in ['direct','switch','typed','browser']:
    dest=lab/(n+'.'+mode+'.cause')
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:
      p=tab();p.wait_for_timeout(600)
      run(p,n,mode,r)
     except Exception as e:r['issue']=str(e)[:135] or type(e).__name__
     dest.write_text(json.dumps(r))
     print(n,mode,r.get('restored'),r.get('chat'),r.get('issue'),flush=True)
  b.close()
