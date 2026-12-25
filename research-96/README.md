# Cuehouse · Study 96

[Open the local A/B review](http://127.0.0.1:48731/96/Review). Rate both pairs before revealing. Submit votes saves locally. Standalone Review.html uses browser storage and a CSV backup.

This is a controlled implementation comparison. Each pair uses an original model output from study 95 and a manual prototype derived from that exact file. It does not measure agent adoption or introduce a new skill version.

## Try it

Edit the notes, then type an unsent draft. Click in notes again and try the browser editing command for Undo. Check which field and cursor change. Repeat with keyboard shortcuts after resetting. Browser menus can vary. After sending, try undo and redo in the now empty composer. The message should remain sent once and changes to notes should survive. Try Tab, Shift+Tab and Reopen. All messages are local simulations.

## Results

| Test | Generated with 2.17.5 | Manual prototype |
|---|---|---|
| Alternate browser undo and redo across fields | 0/2 | 2/2 |
| Protect notes when undoing and redoing in a cleared composer | 0/2 | 2/2 |
| Keyboard undo and redo | 2/2 | 2/2 |
| Keep notes and drafts during offline queue recovery | 2/2 | 2/2 |
| Immediate reload after insertion | 12/12 | 12/12 |

The originals changed notes in the cleared-composer test. Their sent messages stayed in the thread. Both variants passed the composition, selection, redo branching and grouped typing checks. A positive result measures these sequences only. The reload test uses three consecutive insert-and-reload attempts per field per app. It does not simulate OS termination.

## Scope

Edge desktop at 1280 and 390 CSS pixels. The browser editing commands were issued via the debugging protocol, independently of Ctrl+Z. Live A/B checks repeated the first undo and redo with actual click focus and verified draft reopening for all eight panel and width combinations. A temporary inbox passed partial submission, updates and retry. No votes were added to the live database.

Each prototype replaces the two text controls for each room with titled editing documents. The embedded textareas use native history. A messaging bridge transfers committed values and renews the composer after sending. No external network or live accounts. The bridge is a local experiment for trusted synthetic content. Review message boundaries, focus, version restoration, sizing, durability and assistive technology before adapting it to production. No screen reader, physical mobile device, browser outside Edge or real OS input method was tested. Automated focus checks cover naming and forward and reverse keyboard traversal. Layout and preference require human review.

See history.md for proposed guidance. It is deliberately separate from the installed skill. The archive contains standalone apps, the gallery, result files and study scripts. Re-running the scripts needs the local sibling studies and Playwright environment. In checks.csv, native describes the browser command sequence, sent describes the cleared composer check, afterSend covers notes keyboard undo after sending, and the last two columns count reload successes out of three.
