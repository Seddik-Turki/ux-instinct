// Both panes use the same in-memory notebook and simulated speech events.
const guarded = new URLSearchParams(location.search).get('mode') === 'after'
const $ = selector => document.querySelector(selector)
const input = $('textarea'), mic = $('#mic'), cancel = $('#cancel'), post = $('#post')
const rooms = [...document.querySelectorAll('nav button')]
const drafts = ['North branch: ', 'Check the tide at noon.']
const posts = [[['09:40','New leaves on the north branch. Check growth again after the next rain.']],
               [['10:20','The lower pool is clear. Recheck the waterline at the next low tide.']]]
const sample = ['Three new buds.', 'Low tide at noon.']
let room = 0, pending = null, composing = false
function state(message) {
  if (message !== undefined) $('#status').textContent = message
  mic.querySelector('span').textContent = pending ? 'Stop' : 'Dictate'
  mic.setAttribute('aria-pressed', String(!!pending))
  mic.disabled = composing
  post.disabled = !!pending || composing || !input.value.trim()
  cancel.hidden = !pending
}
function paint() {
  rooms.forEach((b,i) => b.setAttribute('aria-pressed',String(i === room)))
  $('h2').textContent = rooms[room].textContent + ' notes'
  input.value = drafts[room]
  input.setSelectionRange(input.value.length,input.value.length)
  $('ul').replaceChildren(...posts[room].map(([stamp,text]) => {
    const row = document.createElement('li'), time = document.createElement('time')
    time.textContent = stamp
    row.append(time,text)
    return row
  }))
  state('Simulated dictation · No microphone needed')
}
function discard() {
  if (!pending) return
  // The simulated service can still deliver a final result after cancellation.
  pending = null
  state('Dictation canceled.')
}
function complete(job) {
  if (pending !== job) return
  if (guarded && (room !== job.room || input.value !== job.draft ||
      input.selectionStart !== job.start || input.selectionEnd !== job.end)) {
    discard()
    return
  }
  pending = null
  const start = input.selectionStart, end = input.selectionEnd
  const left = input.value.slice(0,start), right = input.value.slice(end)
  const words = (/\S$/.test(left) ? ' ' : '') + sample[job.room] + (/^\S/.test(right) ? ' ' : '')
  input.setRangeText(words,start,end,'end')
  drafts[room] = input.value
  state('Dictation inserted. Review before posting.')
}
mic.onclick = () => {
  if (pending) return complete(pending)
  const job = pending = {room, draft:input.value, start:input.selectionStart, end:input.selectionEnd}
  state('Simulating speech in ' + rooms[room].textContent + '…')
  setTimeout(() => complete(job), 2800)
}
rooms.forEach((b,i) => b.onclick = () => {
  if (i === room || composing) return
  if (guarded) discard()
  room = i
  paint()
})
cancel.onclick = () => { discard(); input.focus() }
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && pending && !e.isComposing) cancel.click()
})
input.oninput = () => {
  if (guarded) discard()
  drafts[room] = input.value
  state()
}
input.addEventListener('compositionstart', () => { composing = true; discard(); state() })
input.addEventListener('compositionend', () => { composing = false; state() })
$('form').onsubmit = e => {
  e.preventDefault()
  if (post.disabled) return
  posts[room].unshift(['Just now', input.value])
  drafts[room] = ''
  paint()
  input.focus()
}
paint()
