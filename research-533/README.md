# Pleat · additional directed results · read after voting

[Blind ballot](http://127.0.0.1:48731/530/Review) · [Earlier findings](../research-530/RESULTS.md) · [Verified records](verified.csv)

The eight recorded HTML outputs were exercised in separate offline Edge contexts at 1280 × 860. They have not been changed. Each cell counts apps passing in two repetitions. The interaction checks were conducted with condition labels available to the analyst. They are separate from the blind human ratings.

| Check | Sol plain | Sol guided | Astra plain | Astra guided |
|---|---:|---:|---:|---:|
| Directly drag each wing independently | 2 | 2 | 2 | 2 |
| Escape during both drags restores pose after release | 0 | 2 | 0 | 2 |
| Click each angle track without dragging | 2 | 2 | 2 | 2 |
| Orbit changes viewpoint without changing angles | 2 | 2 | 2 | 2 |
| Pattern and wood change rendered appearance | 2 | 2 | 2 | 2 |
| Open saved design with unequal angles in another tab | 2 | 2 | 2 | 2 |

All four guided apps had already restored the same angles when a fresh tab opened. All four plain apps required opening the saved design to recover those angles. Both behaviors can be appropriate. We did not edit the design between saving and reopening, so the test does not distinguish a durable snapshot from a linked working copy.

### Evidence

- independent.py uses the apparent outer panel faces from the opening images and real mouse events. motion.py separately samples live angles mid-drag, presses Escape and releases the pointer. After a failed cancellation a panel may move away from its original hit point, so normal release is scored in a fresh run. Orbit used the explicit orbit mode when available and a background gesture otherwise. I inspected [first four](pair0.jpg) and [second four](pair4.jpg) screenshots. Columns show before orbit, after orbit, an alternate pattern and an alternate finish. The material trials used a fresh page. The images show a change in appearance, not geometric accuracy or subjective quality.
- save.py changes materials and measures differences in a fixed preview region. alternate.py uses a different finish where the first chosen radio was already active. One app used a programmatic label click for its radio controls. The material check does not establish pointer reachability of those labels.
- persist.py first clicked both tracks at the same fraction. unequal.py verified distinct angles to expose swapped or duplicated values. In one app the left click landed on the starting value. distinct.py repeated it farther along the track. checks.csv preserves the first unequal run. verified.py checks source digests and produces verified.csv using the distinct retest. The native tracks were clicked without holding or moving the pointer. This does not establish precise single-click entry for every degree.
- archive.py found eight relevant keyword matches in 12,053 distinct eligible texts from 20,966 stored records. read_sources.py checked four excerpts by digest. [NHS guidance on dragging](https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/views/accessibility/new-criteria-in-wcag-2-2.njk) motivated testing a single-pointer alternative. [Microsoft pointer interaction guidance](https://github.com/microsoft/Microsoft-Accessibility/blob/b2d6e3ea153b52650a728a05953e55cea7920df5/Accessibility-Considerations-Toolkit/considerations/4.2.8-pointer-interaction.md) explains why sustained dragging can be difficult. Escape and history checks are local study choices.

### Skill implication

Keep existing angle controls visible and test a click away from the thumb. Ensure the opposite panel stays fixed. Begin a direct drag, cancel midway and release over the model. The pose and prior redo path should survive. Test normal release separately from the original pose. Preserve the visual hierarchy by reusing the angle controls that are already part of the design.
