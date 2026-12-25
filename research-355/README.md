# Errata · editorial workflow

[Blind review](http://127.0.0.1:48731/355/Review) · [Results](audit.csv)

Four pairs across GPT-6.2 Sol and GPT-6.3 Astra, two independent generations per model and condition. The automatic guidance came from 2.17.88. The synthetic prompt in brief.txt supplied the product and offline setting. Neither arm was asked about Undo or keeping the cursor in place.

Type in the manuscript, then in chat. Refocus the manuscript and undo. In every control this changed chat. All four assisted builds restored prose without disturbing chat and supported redo. After switching stories all four assisted builds retained the selected text and three retained the reading position within 35 pixels after refocus. No controls retained the selection. The follow-up in research-360 isolates one scroll loss.

All eight preserved the later draft and displayed a single queued message through two reconnects and reopening. Intentionally sending the same text again displayed a second copy. This is a local display test with navigator.onLine set to true for the in-app switch while actual requests stayed blocked. Two early offline traces are preserved separately. There is no delivery server. Enter sent in two of four per condition. Multiline conventions differ.

Average generated tokens were 13,618 unassisted and 19,592 assisted. This one task cannot establish general superiority. Visual preference remains a separate blind vote.

Run audit.py --live with Playwright and Pillow from here to verify the stored evidence. Gallery checks covered 400 replay states, all eight standalone tabs, native fullscreen at desktop and phone widths on both sides of the opening pair and test ballots with isolated storage. The fullscreen button keeps the current instance. A separate tab opens a fresh isolated preview.
