# Returning to a manuscript

[Open the interactive comparison](http://127.0.0.1:48731/360/Review). Switch stories after selecting a line well below the fold. Come back and check the viewport before and after focusing the editor.

This is a controlled repair of one Errata build and is excluded from model scores. experiment.py compares the original with two local variations. Resizing an invisible manuscript collapsed its scroll position even though its selection survived. Skipping hidden sizing and separately tracking the last visible offset each preserved the 1,010 px offset. The live pair uses the smaller guard. Standalone replay reproduced the original jump and the guarded return. The fullscreen check passed on both sides at both tested widths.

The source, variants and screenshots are local synthetic fixtures. This demonstrates one failure mechanism in Edge. It does not establish effectiveness across editors.
