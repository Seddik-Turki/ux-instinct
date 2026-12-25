## Reading the results

[Per-build data](results.csv) · [Usage](usage.csv) · [Separate local fixes](http://127.0.0.1:48731/230/Review)

The same synthetic prompt was used twice per arm on Astra 6.3 and Sol 6.2. The automatic local hook supplied 743 characters of inline guidance to each assisted generation. It recognized offline messaging but missed document editing in “revise the sound brief”. These are results for the frozen route including that miss. The prompt subsequently informed 2.17.51 development. A follow-up with the revised cue is a diagnostic on a known prompt.

One control failed on startup in both viewport sizes because the waveform calculation used an unparenthesized negative base before exponentiation. The original is in the gallery. Its interaction cells are blank in results.csv and labeled Startup error in the replay. Positive success rates use all four builds per arm. Error counts marked lower is better should be read among runnable builds. Where a modal blocks concurrent edits, that workflow is unavailable and counts as incomplete. The local syntax and messaging changes in study 230 are excluded.

The deliberate repeat test explicitly replaces leftover composer text before sending the second copy. It requires two transcript copies and a private draft after reconnecting twice and reopening. A separate metric tests whether the app itself cleared the composer. Timer probes are diagnostic. Storage and network are simulated. A transcript count does not establish server delivery.

The phone navigation adapters were updated after inspecting the offscreen menu and separate chat drawer. The first Sol control uses a textarea for the displayed brief, so the corrected departure probe reads its value. Earlier attempts have .initial suffixes. Raw generated pages are unchanged. The gallery approximates storage in sandboxed previews. Use the recorded data for original behavior. No visual preference has been inferred.

For the app that mounts just one panel, the harness opens Engineer chat and Sound brief using their native tabs and edits the Concept field. During two-tab editing the hidden draft is marked Separate tab while an edit is active. Tests that require both panels in the same view are marked unavailable. One other build uses a modal editor.

Two desktop DOM warnings flagged the project name and reel label. Inspection of the 1280-pixel screenshots showed visible separation in both. A heading box overlapping a label box does not establish overlapping letters.

The gallery matched 2,768 replay rows, including 346 startup placeholders, and 32 panel checks. Four panel checks verified the nonstarting state. A preview-only fallback ignores a denied history URL update in one project switch. The four affected panel checks then agreed with the source app. Submission, edits, failure handling and retry passed on a disposable server.

Median uncached input was 940 tokens without and 7,671.5 with guidance. Median output was 19,322 and 20,127. Two failed tool commands were logged in one assisted generation. Cache hits differed substantially.
