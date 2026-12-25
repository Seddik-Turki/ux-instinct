from pathlib import Path
import re
assert not Path('freeze.json').exists()
src=Path('../research-193')
for n in ['study.py','host.py','freeze.py','scout.py','common.py','frames.py','layout.py','sweep.py','costs.py','exercise.py','workflow.py','handoff.py','transfer.py','boundary.py','panel.py','preview.py','bridge.py','child-storage.js','check_sequence.py','panelcheck.py','compare.py','ballot_test.py','report.py','samples.py','replay.js','replay.html','departure.py','diagnose.py','contact.py']:
 s=(src/n).read_text(encoding='utf8')
 if n=='host.py':
  s=s.replace('research-187','research-196').replace('2.17.39','2.17.41')
  s=re.sub('[0-9a-f]{64}','2b8f0d566658bd70e3535d374e8d300629a3368ad0649e51eb5db8bf4589a645',s)
 if n in ['compare.py','panelcheck.py','check_sequence.py','ballot_test.py','report.py','departure.py','replay.js','replay.html','handoff.py','exercise.py']:
  s=s.replace('193','197').replace('2.17.39','2.17.41').replace('Palabra','Cabinet').replace('Translation desk','Exhibition desk').replace('The Orchard','Tide Pools').replace('Low Tide','Night Garden').replace('chapter','exhibit').replace('Chapter','Exhibit').replace('Translation','Label').replace('translation','label')
 Path(n).write_text(s,encoding='utf8')
Path('selectors.json').write_text('{}')
Path('brief.txt').write_text("""Build Cabinet, an exhibition workspace for a small natural history museum. It has three exhibits called Tide Pools, Night Garden and Wayfinders. For each exhibit, the curator can edit the wall label and chat with the illustrator. Include original specimen illustrations, a catalogue of objects, the label word count and an offline toggle. Populate the exhibits with distinct material and realistic conversations. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.""")
Path('protocol.md').write_text("""Fresh Cabinet brief, frozen version 2.17.41. Use two generations per model per arm with order reversed in the second pair. No other design skill, hints in the brief or quality retries. Compare the model alone and the automatically routed inline context, even on a miss. Visual preference stays independent.

Primary. Insert a unique marker in Tide Pools, switch to Night Garden and insert a different one. Undo twice and Redo twice. Compare every value and focus, return to Tide Pools and check both exhibits after a restart. Score wall labels and chat via shortcuts and browser commands twice independently. Use explicit Save when necessary. Distinguish absent controls and unsupported flows. Secondary. In one session edit A and B, then return to A and Undo and Redo A, then B. Distinguish isolation, retaining history on return and recovering text on restart. Test offline handoff, interruption after Send, sequential typing to empty and layout at multiple widths. No application receives the test steps.""")
