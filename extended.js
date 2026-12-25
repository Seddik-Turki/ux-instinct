const pause=ms=>new Promise(resolve=>setTimeout(resolve,ms))
const button=(w,label)=>Array.from(w.document.querySelectorAll('button')).find(b=>b.textContent.trim()===label)
export const extended={
 board:{
  patch:'patch.txt',title:'Come back to an unfinished diagram',
  hint:'Draw on either canvas or add the same step to both. Reload and look for the pink box.',
  run:'Add step & reload both',repo:'excalidraw/excalidraw/tree/v0.18.1/packages/excalidraw',
  detail:'Both panels embed Excalidraw 0.18.1 in a minimal host. Before keeps the drawing in memory. After saves the scene in this tab and restores it on reload. This tests an integration decision. It makes no claim about the hosted Excalidraw website.',
  fact:'Session storage normally survives a reload in the same tab. It can be unavailable or full. Use sample work only.',ref:'https://developer.mozilla.org/en-US/docs/Web/API/Window/sessionStorage',label:'MDN · Session storage',
  initial:'Make a change in each editor, then refresh the page. Reset clears the saved drawing.',
  ready:w=>w.boardReady,
  async play(ws,reload){
   ws.forEach(w=>w.addDecision())
   if(!ws[1].boardSaved)return 'The browser could not store the drawing. Enable session storage and reset.'
   await reload()
   return ws[1].board.getSceneElements().some(e=>e.text==='Follow up')?'Look below Ship. The pink Follow up step survived the reload in After.':'The drawing did not restore. Check session storage and reset.'
  }
 },
 cart:{
  patch:'patch.txt',title:'Keep a basket through a refresh',
  hint:'Add two of the same shirt, reload and reopen the basket. Compare totals, then try Esc.',
  run:'Add two & reload both',repo:'jeffersonRibeiro/react-shopping-cart/tree/069c143463023c53252881a4105a22c80d2001c4',
  detail:'This React storefront uses its bundled product catalog. Checkout only shows a sample total. After stores product IDs and quantities in this tab, recalculates the subtotal from the catalog and returns focus to the opener when you dismiss the drawer.',
  fact:'The modal dialog pattern describes keeping Tab inside the dialog, closing with Escape and normally returning focus to the opener. Cart recovery is a separate design choice.',ref:'https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/',label:'W3C · Modal dialogs',
  initial:'Try Add to cart, then press Escape. Reset clears the saved basket.',
  ready:w=>button(w,'Add to cart')&&w.document.querySelector('[data-drawer]'),
  async play(ws,reload){
   if(ws.some(w=>button(w,'Checkout')||w.document.querySelector('[data-drawer]').textContent.trim()!=='0'))return 'Reset to start the two-shirt test with empty baskets.'
   ws.forEach(w=>button(w,'Add to cart').click())
   await pause(350)
   ws.forEach(w=>button(w,'+').click())
   await reload()
   ws.forEach(w=>w.document.querySelector('[data-drawer]').click())
   return 'Compare quantities and subtotals. Click inside a drawer and press Escape.'
  }
 },
 chat:{
  patch:'patch.txt',title:'Follow a busy conversation',
  hint:'Receive 12 messages. Scroll up in After and run it again to check that you keep your place.',
  run:'Send 12 replies to both',repo:'socketio/socket.io-chat-platform/tree/0f15a17e68145b456b32557a6d09169695f468a4/vue-client',
  detail:'Both use the Socket.IO Vue client with simulated users and messages. After checks the scroll position before new messages arrive. It follows the thread at the bottom, leaves older messages in place while you read, and guards Enter during text composition.',
  fact:'Scroll offsets can be fractional. We use a small tolerance when testing the bottom. When to follow messages is a product decision.',ref:'https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollHeight',label:'MDN · Detect the scroll boundary',
  initial:'Send a sample message for a simulated reply. Nothing goes to another user.',
  ready:w=>w.deliver&&w.document.querySelector('textarea'),
  async play(ws){
   ws.forEach(w=>w.deliver())
   await pause(150)
   return 'Look for “Ready to ship!” at the end. Scroll up in After, then send another batch.'
  }
 }
}
