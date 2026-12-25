from directed import *
def examine(b,file):
 path=dest/(file.stem+'-extended.json')
 if path.exists():return
 d={'source':sha(file.read_bytes())}
 try:
  with application(b,file,1280) as (tab,errors):
   p=tab();p.set_default_timeout(6000);p.wait_for_timeout(770)
   typein(p,one,True)
   button(p).click()
   p.wait_for_timeout(590)
   d['sent']=snapshot(p)
   typein(p,two,True)
   d['start']=value(p)
   for k,key in [('undo','Control+z'),('redo','Control+Shift+z')]:
    d[k]=[]
    for i in range(len(two)+4):
     p.keyboard.press(key);p.wait_for_timeout(180)
     d[k].append(value(p))
   d['errors']=errors
   d['valid']=not errors and d['sent']==['',1,0] and d['start']==two
   d['empty']='' in d['undo']
   d['returns']=any(one in t for t in d['undo']+d['redo'])
   d['correct']=d['empty'] and all(two.startswith(t) for t in d['undo']+d['redo']) and d['redo'][-1]==two
 except Exception as e:d.update(valid=False,issue=str(e)[:120])
 path.write_text(json.dumps(d))
 print(file.stem,d.get('valid'),d.get('correct'),flush=True)
if __name__=='__main__':
 with browser() as b:
  for file in sorted((root/'outputs').glob('wardrobe-*.html')):
   assert read(file.with_suffix('.json'))['output']==sha(file.read_bytes())
   examine(b,file)
