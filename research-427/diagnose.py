from probe import *
n='show1-sol-nudge'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 runs=[]
 for undo in [1,2,3]:
  with application(b,out/(n+'.html'),1280) as (tab,errors):
   p=tab();p.wait_for_timeout(860)
   for k,t in zip(fields,['Gold 39. ','Leaf 42. ','Send 54.']):insert(p,n,k,t)
   click(p,n,'send');p.wait_for_timeout(470)
   insert(p,n,'chat','Draft 67.')
   row=[]
   for j,key in enumerate(['']+['Control+z']*undo+['Control+Shift+z']*3):
    if key:p.keyboard.press(key)
    p.wait_for_timeout(485)
    row.append([key,val(locate(p,n,'chat')),locate(p,n,'log').inner_text().count('Send 54.')])
   print(undo,row,errors,flush=True);runs.append(row)
 (root/'redo-followup.json').write_text(json.dumps(runs))
 b.close()
