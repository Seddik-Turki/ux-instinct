# Additional browser checks · read after voting

[Eight blind pairs](http://127.0.0.1:48731/530/Review) · [Earlier results](../research-530/RESULTS.md) · [3D checks](../research-533/README.md)

Offline Edge tested the same 16 generated apps in disposable browser contexts. These checks do not submit human votes, change the ballot or rank designs.

## Chat

All eight apps retained a manually scrolled draft position at the top of a 20-line draft through rotation and back. After selecting the first four characters of line two and rotating again, all retained the exact selection and inserted the replacement at the intended location. All eight toggled one existing reaction and changed its count by one. Pinned requests were visible through the existing controls or by scrolling to an inline section. [Phone navigation](0.jpg) and [pin access](pins.jpg) show the controls. Routing a reviewer explicitly to these actions cannot measure how easily someone would discover them.

At 390 × 844, the scan recorded 517 reaction-center samples at up to 13 positions per thread. One thread fit without scrolling, producing 72 redundant samples. At 390 × 560 all eight could scroll to nine distinct positions, producing 168 more samples. None of the 613 retained observations had an obstructed reaction center. This is a repeated geometry measurement, not 613 distinct buttons. Only one existing reaction per build was actually clicked.

Five apps displayed a jump action in the shorter view. All five reached the bottom from a state where the action was visible, including one retested partway down. In one app a floating jump action obscured text at two of nine positions, despite clearing every reaction center. A temporary CSS change gave the button its own row. It used 30 px of thread height while visible and cleared all nine tested positions. The same percentage can land on a slightly different line after this layout change. [Before](2-overlap.jpg) · [Local adjustment](2-middle.jpg). No deduction for absent controls.

## Visual review and zoom

[Phone configurators](screen390-0.jpg) · [Phone conversations](wardrobe390-0.jpg) · [Desktop conversations 1](wardrobe1280-0.jpg) · [Desktop conversations 2](wardrobe1280-4.jpg)

In the phone configurators the patterned screen generally remains the main object. Some openings emphasize settings or a large title. A narrow opening angle can make an outer panel hard to identify. The dense in-view controls compete for space with the lower edge of the model. In chat the costume imagery and room heading are recognizable. Pinned strips take space above the first message and the start of an image can sit above the visible scroll area. Navigation uses either a visible menu icon or a horizontal room strip. The sheets are reduced-size review aids. Assess typography and alignment at native size in the ballot. These are analyst observations, with condition labels available, and are separate from any user ratings.

At 1280 × 860 six editors used a zoom button and two used a wheel gesture over the scene. The 280 × 227 central scene sample changed after the input in every editor. After pressing Tab to the first range control, no sampled pixel differed from the zoomed state by more than 15 in any RGB channel. The page stayed at scroll position zero. This checks apparent stability, not numerical camera state at every width.

## Reproduction

Run scan.py, access.py, editing.py, jump.py, retry.py and audit.py in this folder. sheets.py and openings.py prepare local review sheets. zoom.py records desktop focus checks. The retry applies CSS only to case 2. In the other cases it tries the existing jump action from a different scroll position. The jump scan tests text rectangles at a sample point within their overlap. It can miss small overlaps, images and content between positions. Manual scrolling in the draft was simulated via scrollTop. Selection and replacement used keyboard events.
