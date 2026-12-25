from pathlib import Path
src=Path('../research-415/candidate/route.py').read_text(encoding='utf8')
a=src.index("    note=' Clone saved text.")
b=src.index('   if len(cue)<=LIMIT:return cue',a)
s=src[:a]+"""    cue=('UX Instinct - Design first. Check startup. Fit the projected object clear of labels at desktop, split and phone widths. Separate storage and projection names. Match precision. Size before drawing. '
         'Pick visible geometry. Orbit separately. Turn on fixed pivot. Keep grab offset. Raycast turn plane. Unwrap signed angles. At stops clamp pose, retain raw total. Guard pivot. Edge-on lock perpendicular to projected axle. Reproject grip on resize. '
         'Owner alone commits on up. Escape, Tab away, blur, cancel or lost capture restores pose and redo. Ignore late release. Focus picked part. Arrow keys nudge. Group repeats to keyup. Ctrl/Cmd+Z, Shift redo in scene or slider. Ignore typing and IME. '
         'Clone both texts per edition. Archive edits before restore. Restore text editions as one edit. From either field Ctrl+Z recovers BOTH texts. Offer Undo. Keep pose and chat. Test reopen. Undo local typing first. At restore boundary route Undo and Redo across both fields. Keep focus. Test immediate Ctrl+Shift+Z.')
    if matched & {'chat','outbox'}:
     cue+=' Prefix SVG IDs. Test Send click and single-line Enter on restored drafts. Respect multiline and IME. Isolate native Undo via titled srcdoc per field and project. Match style. Check message source. Save changes only. Skip preedit. Protect competing drafts. Send once per revision. Retire sent history across tabs. Keep later edits.'
     if 'outbox' in matched:cue+=' Clear on durable enqueue. Retry by ID on reconnect.'
     if '--files' in detail:cue+=' Real file picker per draft.'
     if '--thread' in detail:cue+=' Keep reply IDs and scroll.'
""" +src[b:]
Path('candidate/route.py').write_text(s,encoding='utf8')



