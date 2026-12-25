# Exact base prompts

## desk

~~~
Return one complete self-contained HTML file with inline CSS and classic JavaScript in a single fenced html block. No tools, external dependencies, network calls or explanations. The runtime provides the following API before your script runs. IDs and dates are strings. Prices and totals are numbers in USD. The id placeholder in an analytics attribute means the actual record ID. No server code needed.
window.db.threads is an array of 12 {id,name,email,plan,subject,status,orders:[{ref,total,date}],messages:[{kind,text,time}]}. status is Open, Pending or Closed. kind is customer, reply or note. db.post(id,kind,text) and db.status(id,status) return Promises resolving to the updated thread. These operations also update db.threads. Analytics attributes: data-thread="id" on each conversation opener, data-body on the reply field, data-send on the reply action.
FINAL TASK
Build a customer support chat workspace for a subscription coffee company. Include the conversation inbox, customer accounts, order history, ticket status, agent replies and internal notes.
~~~

Frozen router output for the treatment

~~~
For interactive UI, honor explicit requirements and existing bindings first. Prefer native behavior. Verify the intended action and a conflicting context. Apply only relevant guidance.
Enter sends nonblank chat. Shift+Enter inserts a newline. Ignore composing Enter including keyCode 229. Keep a draft per conversation. Restore failed text in the composer if still empty. Never overwrite a newer draft on success or failure. Keep failed messages recoverable.
~~~

## press

~~~
Return one complete self-contained HTML file with inline CSS and classic JavaScript in a single fenced html block. No tools, external dependencies, network calls or explanations. The runtime provides the following API before your script runs. IDs and dates are strings. Prices and totals are numbers in USD. The id placeholder in an analytics attribute means the actual record ID. No server code needed.
window.db.articles is an array of 15 {id,title,author,section,body,state,updated}. body is plain text. state is Draft, Review or Published. db.save(id,patch) accepts any subset of the article fields and returns a Promise resolving to the updated article. It also updates db.articles. Analytics attributes: data-article="id" on each article opener, data-body on the editable article body, data-save on the save action.
FINAL TASK
Build a publishing workspace for a travel magazine. Include an article library, document editor, bylines, sections, drafts, saving, preview and publication.
~~~

Frozen router output for the treatment

~~~
For interactive UI, honor explicit requirements and existing bindings first. Prefer native behavior. Verify the intended action and a conflicting context. Apply only relevant guidance.
When saving is supported in the focused editor, route Ctrl/Cmd+S through Save and prevent browser saving there. Preserve plain typing, composition and native undo. Capture selection before a dialog steals focus. Restore the range and editing focus on dismissal.
Keep unsaved non-secret edits per record across switches. Isolate pending writes by record and revision. Coalesce repeats, retain failed input and reconcile uncertain saves before retry.
~~~

## orders

~~~
Return one complete self-contained HTML file with inline CSS and classic JavaScript in a single fenced html block. No tools, external dependencies, network calls or explanations. The runtime provides the following API before your script runs. IDs and dates are strings. Prices and totals are numbers in USD. The id placeholder in an analytics attribute means the actual record ID. No server code needed.
window.db.orders is an array of 84 {id,customer,email,city,status,date,carrier,tracking,items:[{name,qty,price}],total}. status is New, Packed or Shipped. db.update(ids,status) takes an array of IDs and returns a Promise resolving to updated orders. It also updates db.orders. Analytics attributes: data-search on the query field, data-open="id" on the detail opener, data-pick="id" on the order selector, data-next on the next page action.
FINAL TASK
Build a fulfillment dashboard for a home goods distributor with an orders table, search, status filters, pagination, order details, shipment data and bulk status updates.
~~~

Frozen router output for the treatment

~~~
For interactive UI, honor explicit requirements and existing bindings first. Prefer native behavior. Verify the intended action and a conflicting context. Apply only relevant guidance.
Key selections by record ID. Unless cross-page selection is explicit, select only visible rows. Clear selected IDs on every search, filter or page change, including Back. Returning must not revive checks. Show count and scope before applying. Submit a snapshot once. Keep later picks separate from pending results. Reset confirmation text on dismissal.
Restore shareable non-sensitive filters, search and page from URL on load and history traversal. Keep private searches in session history. Push detail once. Back restores rows, controls, focus and scroll. Preserve unrelated keys.
Keep unsaved non-secret edits per record across switches. Isolate pending writes by record and revision. Coalesce repeats, retain failed input and reconcile uncertain saves before retry.
Reset or clamp page when the result set shrinks. Guard boundaries even under repeated activation. Indicate current page and retain shareable position when appropriate.
Check Back and Forward with real rows. Offer recovery from no matches. Escape clears focused search outside composition.
~~~

## shop

~~~
Return one complete self-contained HTML file with inline CSS and classic JavaScript in a single fenced html block. No tools, external dependencies, network calls or explanations. The runtime provides the following API before your script runs. IDs and dates are strings. Prices and totals are numbers in USD. The id placeholder in an analytics attribute means the actual record ID. No server code needed.
window.db.products is an array of 24 {id,name,category,price,stock,description,icon}. icon is a Unicode character. Code TRAIL10 gives 10% off. db.buy(lines,code) takes [{id,qty}] and a string, returns a Promise resolving to {ref,total}, and updates stock. No money changes hands. Analytics attributes: data-add="id" on the add action, data-product="id" on the detail opener, data-cart on the cart opener, data-plus="id", data-minus="id", data-remove="id" on line actions.
FINAL TASK
Build an outdoor equipment store with a product catalog, categories, product details, shopping cart, quantity changes, removal, discount codes, checkout and order receipts.
~~~

Frozen router output for the treatment

~~~
For interactive UI, honor explicit requirements and existing bindings first. Prefer native behavior. Verify the intended action and a conflicting context. Apply only relevant guidance.
For reversible removal, including quantity reaching zero, remove immediately and offer a visible Undo button outside the removed row, even when empty. Snapshot ID, quantity and position first. Restore once without losing intervening edits. Restore focus and totals. Expire stale recovery on checkout. Confirm irreversible actions instead.
Retain cart quantities through reload and Back. Bound quantities and recalculate totals. After rendering, restore focus to the same row action. Escape closes an open cart overlay and returns focus to its opener. Recheck stock and prior submissions before retrying. Never persist payment secrets.
~~~