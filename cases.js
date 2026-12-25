import {extended} from './extended.js'
export const cases={
 ...extended,
 todo:{
  title:'Recover a cleared task list',hint:'Clear the completed tasks. Then try to bring them back without retyping them.',run:'Clear completed in both',
  repo:'tastejs/todomvc/tree/ff43b02e59dfa604386bb382034b2cd07c2bcd8a/examples/javascript-es5',
  detail:'TodoMVC’s ES5 example starts with four sample tasks. The updated version records deleted IDs and positions and offers Undo for the whole removal. Ctrl or Cmd + Z also works outside text fields. Add a new task before undoing to check that it survives.',
  fact:'Reversal is one way to protect against errors. This Undo control is our design choice.',ref:'https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-all.html',label:'W3C · Error prevention',
  initial:'Both lists start with the same two completed tasks.',
  ready:w=>w.document.querySelectorAll('.todo-list li').length===4,
  async play(ws){for(const w of ws)w.document.querySelector('.clear-completed').click()
    return 'Compare the lists. Look below the updated list for Undo.'}
 },
 grid:{
  title:'Keep a search through reload',hint:'Use the sample query “Lee”. Try Esc in the restored field. Queries appear in the URL.',run:'Filter & reload both',
  repo:'vuejs/docs/tree/f66b5825d64a722ea6abc6eaae9974aa09c0c109/src/examples/src/grid',
  detail:'Vue’s grid runs its original templates, filter and sort. The change keeps this public sample query in the URL, restores it on reload and reports the matching count. Never use this URL pattern for private searches.',
  fact:'A displayed result count can be announced without moving focus. WCAG does not require adding a count to every search.',ref:'https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html',label:'W3C · Status messages',
  initial:'The example uses the same four records and Vue filter in both panels. Use public sample queries only.',
  ready:w=>w.document.querySelector('#search input'),
  async play(ws,reload){
   for(const w of ws) {
    const input=w.document.querySelector('#search input')
    input.value='Lee';input.dispatchEvent(new w.Event('input',{bubbles:true}))
   }
   await reload()
   return 'Check the search field and row count after reload. Try Esc in the restored field.'
  }
 },
 editor:{
  title:'Resume an interrupted draft',hint:'Edit the sample XML in both editors and reload the panels. Use sample text only.',run:'Edit & reload both',
  repo:'codemirror/codemirror5/blob/5.65.16/demo/activeline.html',
  detail:'The Active Line demo contains the same synthetic XML in both panes. The updated copy retains text and selection for this tab session when browser storage is available. Reset clears this demo draft.',
  fact:'Session storage normally survives a reload in the same tab. It is not a durable backup.',ref:'https://developer.mozilla.org/en-US/docs/Web/API/Window/sessionStorage',label:'MDN · Session storage',
  initial:'The example edits the title and selects the change. Your draft stays in this browser tab.',
  ready:w=>w.editor?.getValue,
  async play(ws,reload){
   if(!ws.some(w=>w.editor.getValue()!==w.document.querySelector('textarea').defaultValue)){
    for(const w of ws){
      w.editor.replaceRange('Revised draft',{line:2,ch:11},{line:2,ch:22})
      w.editor.setSelection({line:2,ch:11},{line:2,ch:24})
    }
   }
   await reload()
   return 'Compare the text and selection after reload. If you made edits, the example used them.'
  }
 },
 orbit:{
  title:'Return to the starting view',hint:'Drag to orbit, then double-click or press Home. Click the scene and press F for fullscreen.',run:'Zoom both views',
  repo:'mrdoob/three.js/blob/r180/examples/misc_controls_orbit.html',
  detail:'Three.js OrbitControls uses a fixed seed for repeatable cone placement. The updated canvas gains keyboard focus, a return to the initial camera and a fullscreen shortcut. Reset also clears remaining motion. The buttons above each version belong to the comparison page.',
  fact:'Single-letter shortcuts can be scoped to focus. F and Home are choices for this viewer. Fullscreen depends on browser support and a user gesture.',ref:'https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html',label:'W3C · Character key shortcuts',
  initial:'WebGL 2 is required. Try both camera controls in the same browser.',
  ready:w=>w.document.querySelector('canvas'),
  async play(ws){
   for(const w of ws)for(let i=0;i<8;i++)w.document.querySelector('canvas').dispatchEvent(new w.WheelEvent('wheel',{deltaY:-12,clientX:160,clientY:160,bubbles:true,cancelable:true}))
   return 'Double-click each scene to test whether it returns to its starting view.'
  }
 }
}
