from chatcheck import *
def trial(b,n,file):
 path=dest/f'{n}-{file.stem}-traverse.json'
 if path.exists():return
 r=dict(source=sha(file.read_bytes()))
 try:
  with application(b,file,1280) as (tab,errors):
   p=tab();p.bring_to_front();p.wait_for_timeout(660)
   typein(p,'Alpha',True);button(p).click();p.wait_for_timeout(480)
   r['sent']=value(p)=='' and 'Alpha' in p.locator('body').inner_text()
   typein(p,'Bravo',True)
   h=[value(p)]
   for key in ['Control+z']*7+['Control+Shift+z']*7:
    p.keyboard.press(key);p.wait_for_timeout(130);h.append(value(p))
   r.update(errors=errors,history=h)
   r['pass']=r['sent'] and h[0]==h[-1]=='Bravo' and h[7]=='' and all('Bravo'.startswith(v) for v in h) and all(len(h[i])>=len(h[i+1]) for i in range(7)) and all(len(h[i])<=len(h[i+1]) for i in range(7,14)) and not errors
 except Exception as e:r['issue']=str(e)[:140]
 path.write_text(json.dumps(r));print(path.name,r.get('pass'),flush=True)
if __name__=='__main__':
 with browser() as b:
  for n,_,_,_,f,r in jobs():
   if r['valid'] and n!=515:trial(b,n,f)
