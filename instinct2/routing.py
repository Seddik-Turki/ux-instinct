import importlib.util,csv
from pathlib import Path
from generate import route
spec=importlib.util.spec_from_file_location('old',Path('../instinct/frozen/package/route.py'))
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
probes={
'undo':[
'Build a storefront with a basket, line-item removal and promo codes.',
'Create a shopping cart with editable quantity controls.',
'Fix removing a row from the order editor.',
'Add reversible deletion to my list of invoices.',
'Let staff delete selected records.',
'Support a cart with decrement and quantity changes.',
'Enable deleting an item in the inventory view.',
'Add a remove action to each row in my cart.',
'Build a files page with bulk deletion.',
'Make it possible to remove items from a reading list.'],
'bulk':[
'Create an order queue with bulk status updates.',
'Build an inbox with batch ticket assignment.',
'Allow supervisors to archive multiple records.',
'Support bulk priority changes on open tickets.',
'Let merchants mark several orders as shipped.',
'Add editing for selected products.',
'Make it possible to change the owner of many tasks together.',
'Enable mass price updates in the inventory UI.',
'Create a list with mass actions and filters.',
'Implement batch operations for selected rows.'],
'none':[
'Build a landing page for bulk discounts.',
'Explain bulk status updates in an API.',
'Write documentation for batch processing.',
'Remove the shopping cart badge from the header.',
'Build a shopping cart without undo.',
'Add a backend-only service for mass updates.',
'Build a shipping dashboard without any bulk actions.',
'Design a form to request data removal.',
'Build a product gallery with background removal.',
'Fix the checkout coupon field.',
'Create a dashboard for wholesale bulk pricing.',
'Update CSS only for a basket drawer.',
'Add a batch number field to the order form.',
'Remove the word bulk from the order heading.',
'Implement a batch processing status page for overnight jobs.',
'Build a page for uploading inventory files.']}
with open('routing.csv','w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['prompt','expected','old','new'])
 for label,qs in probes.items():
  totals=[0,0]
  for q in qs:
   vals=[]
   for i,m in enumerate([old,route]):
    hits=set(m.select(q)[0])&{'bulk','undo'}
    ok=(not hits if label=='none' else label in hits)
    if not ok and i:print('review',label,q,hits)
    totals[i]+=ok;vals.append(' '.join(sorted(hits)))
   w.writerow([q,label,*vals])
  print(label,totals,len(qs))
