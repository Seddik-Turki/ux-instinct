def local_editors(cue):
 # Reserve recovery semantics before adding field-specific checks.
 text=("UX Instinct - Design first. Follow the brief and design skill. Keep the existing design. For new UI, finish the visual draft and main flow first. Then test UX. "
       "Keep native typing, selection and IME. Scope undo and redo to the focused field and project, even with empty history. "
       "For prose and chat, isolate native history for these two only. Both get one titled srcdoc iframe each per project. Keep mounted on switch. "
       "Undo each, redo both via browser Undo and shortcuts separately. "
       "Check scripts parse, editors open, 320px. Keep Tab order. Use source-checked postMessage, never use contentDocument. Check self.origin. "
       "Bind direct Send click. Clear on enqueue. Keep any iframe, replace matching input and rebind handlers. Ignore blur saves from retired inputs. "
       "Queue before await. Focus before await. Type without clicking. Never steal focus or revive a sent message. Keep failed and newer drafts. "
       "Save changed fields on close too. Exclude preedit. Use addEventListener for compositionend. Verify IME commit on reload. "
       "IME cancel adopts newer drafts across tabs. Only on conflict, both drafts selectable on reopen. "
       "Queue once per project and draft revision. Keep intentional repeats. Verify two reconnects. Offline, click Send at its center. ")
 if 'native number inputs' in cue:
  text=text.replace('Clear on enqueue. Keep any iframe','Clear on enqueue and keep any iframe')
  text+='Use native number inputs. Test Up/Down. '
 if 'keyboard moves' in cue:text+='Alt+Up/Down keyboard moves on handles. Keep IDs, drafts and focus. '
 if 'Retry per item' in cue:text+='Show queued/sent/failed and Retry per item. '
 return text+'Test controls at short heights. Keep the focal point, hierarchy and usable alternatives intact.'


