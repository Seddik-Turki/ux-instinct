# Phone typography stress test · read after voting

36 existing Marquee, Fieldwork and Plinth generations, split equally between Sol 6.2 and Astra 6.3. No paid generation or human ballot was used. The earlier galleries and frozen pilot stay unchanged. The narrow view catches problems that are hard to see in a desktop opening image.

| View | Page overflow | Direct interaction |
| --- | ---: | --- |
| 390 × 844, original | 0/36 | Opening only |
| 390 × 844, wider spacing | 0/36 | Opening only |
| 390 × 844, 25% larger HTML text | 0/36 | Opening only |
| 320 × 640, original | 1/36, one pixel | Opening only |
| 320 × 640, wider spacing | 4/36, 10 to 47 px | 23/24 chats sent once. 24/24 slider adjustments hit and reversed. |

All four narrow overflows with wider spacing occurred in stage editors. The failed Send was in a **different** app with zero document overflow. This audit sampled controls and reviewed individual screenshots. It is not an accessibility conformance test or a preference measure.

## Two concrete examples

[Clipped Send](narrow/509-show1-sol-control-typed.jpg) · [Local repair](repair/typed.jpg). At 320 × 640 the 69 px button began at x=301. Its center was outside the screen. The header's minimum width stretched a shared column inside a clipped parent. Allowing the track to shrink and the heading and actions to wrap moved Send to x=231. A direct click cleared the draft and inserted one message. In the same-session normal-size comparison, the 320 and 390 px openings were pixel-identical before and after the patch. At larger spacing, wrapping the heading can reduce room for messages.

[Fourth tab focused](nav.jpg) · [After revealing the tab](nav-repair.jpg). The focused room tab extended to x=396 in a 320 px view. Enter could select it while the name remained unreadable. The prototype reveals the focused tab locally and lets the title and adjacent controls wrap. The selected room changed correctly. Earlier neighbors can scroll out of sight.

## Method

- archive.py streamed 20,966 records, retained 12,053 distinct texts at least 180 characters long from the selected source allowlist and matched 38 on typography terms. read_sources.py checked five passages against digests. The [source notes and skill checks](text-checks.md) link the relevant NHS and GOV.UK pages. The numeric stress settings here are test inputs.
- test.py tests an offline Edge frame. Spacing uses line height 1.5, letter spacing 0.12 em, word spacing 0.16 em and paragraph end spacing 2 em. The separate text-size simulation scales the computed font size of existing HTML elements by 1.25. It does not model native device text enlargement, shadow content, SVG, canvas or all nested frames.
- narrow.py tests the 320 px opening and interactions. It checks nine points of Send and clicks its center without automatic scrolling. It tabs to both angle controls. report.py matches sources and 180 opening images with their recorded hashes and summarizes the recorded results in summary.json. Page overflow does not measure visual clipping within a panel. A successful arrow adjustment does not establish good framing.
- repair.py and verify.py test disposable changes only. verified.log records the final focus and visibility checks. The optional browser probe now flags substantial clipping by hidden ancestors and a focused control partly outside a scrolling ancestor. This is a heuristic. A normal scroll strip can legitimately have offscreen neighbors. Review the reported locations visually.
- package_probe.py packages 2.18.38 separately. Only the portable visual probe, visual review reference and two documentation files changed. Pilot 2.18.37 remains frozen. The inline guidance is identical. No hosted test has evaluated the new optional tool.
