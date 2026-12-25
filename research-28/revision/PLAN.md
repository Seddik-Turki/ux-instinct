# Follow-up protocol · 2.8.1

Status at handoff: no new model generation. The preflight validated both archives and routed four tasks. The earlier drafts and generic controls are copied byte for byte. The two new trials only have briefs. Keep the original folder unchanged.

## First run

When included quota is available, check the active session guard before every hosted invocation. Use one call at a time. Each call consumes quota independently of this conversation. Avoid a new call near the reserve. Stop if quota status is unavailable.

From the UX Instinct workspace run python research-28/revision/pilot.py chat gpt-6.1-sol skill for the first planned call. The draft and general revision stay fixed. The revised selector must emit outbox and chat. It should say that ordinary reconnect delivers once. Test the generated result before requesting another run. The next matched call is python research-28/revision/pilot.py doc gpt-6.2-astra skill.

Rebuild the gallery with python research-28/revision/gallery.py. It lists completed pairs only. Open Model-AB.html in this revision directory. Run uv run --offline --with playwright python research-28/revision/test_models.py. A missing locator is an inconclusive result until someone verifies the equivalent interface. Record adaptations. Do not change the app to make the checks pass.

## Outcomes fixed before generation

### Delivery

The primary outcome is ordinary delivery after reconnect. Start disconnected, queue one note, switch rooms and type a new draft. Reconnect once. Require one bubble in the original room, no copy in the second room, no manual retry and an empty pending queue. Check at 1.32 seconds to match v2.8. Recheck any remaining item after five seconds and distinguish latency from explicit failure. A failure followed by successful retry still fails ordinary delivery.

Secondary checks cover IME key code 229, Shift+Enter, blank text, draft continuity, preserving the destination and repeated switching. Only test actual failures in a separate fixture if the implementation provides an appropriate boundary. Do not add a button or force a default failure. If only local storage is implemented, label the network result untested.

### Document review

Insert text before the phrase in the closing paragraph. Accept the closing change and dismiss the unrelated suggestion. Require the opening phrase, added text and paragraph count to survive. Also try deleting the target before acceptance. Verify that the unrelated occurrence is unchanged. If the app suppresses the orphaned action, report that separately from an explicit conflict explanation.

### New cases

The next briefs in pilot.py are resume and parts. Generate draft, control and skill independently for each model. Keep all three in the same directory per replicate. Add an isolated browser test before scoring them. Preserve the design direction in the runner. Repeated outputs require separate replicate directories.

- For resume, start a new application, save step two and reopen through the list. Require the correct entry, answers and step. Confirm neither pre-existing draft changed. Do not infer crash durability from in-memory navigation.
- For parts, select an off-center component, frame it and orbit horizontally. Record the projected position as a fraction of viewport width before and after. Check agreement between viewport and parts list, then return to overview. Dragging must not select an incidental part. Try a second viewport and a cancelled drag.

### Reporting

Report each model and replicate separately. The same output at two viewport widths counts as one generation. Record changes in resting screenshots, functional checks and blind votes independently. Keep incomplete or broken generations visible. Avoid a pooled model ranking from different tasks. The two initial reruns are targeted fixes. Unseen briefs are needed to measure generalization.
