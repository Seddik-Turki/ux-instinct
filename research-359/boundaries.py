from workflow import *
def probe(p,n,r,method):
 def text(key):
  t=field(p,n,key);t.click()
  return t
 def snap(k):
  t=text('note')
  note=value(t)
  t=text('chat')
  draft=value(t)
  count=loc(p,n,'log').inner_text().count('Silk 296')
  if method=='keys':p.screenshot(path=out/(n+'.'+k+'.jpg'),quality=80)
  r[k]=dict(note=note,draft=draft,count=count)
 def history(k,undo=True):
  t=text(k)
  if method=='keys':p.keyboard.press('Control+z' if undo else 'Control+Shift+z')
  else:t.evaluate('(e,cmd)=>e.ownerDocument.execCommand(cmd)', 'undo' if undo else 'redo')
  p.wait_for_timeout(310)
 def send():
  if 'send' in cfg[n]:act(p,n,'send')
  else:p.keyboard.press('Enter')
  p.wait_for_timeout(530)
 t=text('note');initial=r['initial']=value(t)
 write(p,t,'Hem 174 ')
 write(p,text('chat'),'Silk 296')
 send()
 snap('delivered')
 assert r['delivered']==dict(note='Hem 174 '+initial,draft='',count=1),'delivery or brief edit failed'
 history('chat')
 snap('emptyUndo')
 history('chat',False)
 snap('emptyRedo')
 write(p,text('chat'),'Thread 728')
 history('chat')
 snap('laterUndo')
 history('chat',False)
 snap('laterRedo')
 history('note')
 snap('noteUndo')
 r['retired']=all(not r[key]['draft'] and r[key]['count']==1 for key in ['emptyUndo','emptyRedo'])
 r['briefSafe']=all(r[key]['note']==r['delivered']['note'] for key in ['emptyUndo','emptyRedo','laterUndo','laterRedo'])
 r['nextDraft']=not r['laterUndo']['draft'] and r['laterRedo']['draft']=='Thread 728'
 r['undoBrief']=r['noteUndo']==dict(note=initial,draft='Thread 728',count=1)
 r['all']=all(r[k] for k in ['retired','briefSafe','nextDraft','undoBrief'])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in cfg:
   if len(sys.argv)>1 and not any(z in n for z in sys.argv[1:]):continue
   f=out/(n+'.html')
   for method in ['keys','browser']:
    dest=f.with_suffix('.'+method)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     p=tab();p.wait_for_timeout(640)
     r=dict(source=matches(f)['output'],errors=errors)
     try:probe(p,n,r,method)
     except Exception as e:r['issue']=str(e)[:155] or type(e).__name__
     dest.write_text(json.dumps(r))
     print(n,method,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors']},flush=True)
  b.close()
