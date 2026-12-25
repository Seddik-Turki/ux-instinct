# Study materials

The earlier [cross-app release](../cross/UX-Instinct-Cross.zip) was copied byte for byte to frozen.zip and extracted before selecting new apps. The SHA-256 in [protocol.md](protocol.md) identifies this exact release. generate.py verifies all archived files and the hashes of the protocol, generator and two design texts in lock.json. The score program and monitor are hashed separately in scorer-lock.json. The harness was implemented during generation using the written rubric. Before any generated build was scored, an original-app check showed that a video's nominal tab index can misrepresent its keyboard reachability. The final scorer uses actual Tab traversal. Original-app scores are diagnostic only.

## Sources

All four apps are [Vanilla Web Projects](https://github.com/bradtraversy/vanillawebprojects/tree/adc66a181a67049fb413c8862181ddc6c45ba22b) at commit adc66a181a67049fb413c8862181ddc6c45ba22b. The tests use the project's expense-tracker, form-validator, sortable-list and custom-video-player directories. These are static teaching examples with real DOM events and state. They share an author and offer no evidence about framework integration, paid services or real customers.

The design contexts are pinned extracts from [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/220148514edcea428b28176f25f9b5e47c702db2/src/ui-ux-pro-max/data/ux-guidelines.csv) and [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md#L12-L168). They were selected before this study for earlier work. See ../bench/hosts/fetch.py and pins.json for the exact row selection and normalization. Put pro.txt and vercel.txt in hosts. The texts are supplied in both conditions. The full design skill workflows, external searches and native discovery are outside the experiment.

## Test conditions

- The hosted generator uses isolated ephemeral Codex CLI sessions with low reasoning effort, tools disallowed in the instruction, and the same app contract and request per pair. It sends no test data or prior outputs. The deterministic local Python router reads the final task. Each generated script runs as an additive enhancement in a fresh Chrome context. Remote page resources are blocked. Generated code is untrusted. Review it and use a disposable environment for replays.
- Chrome uses a 1200 × 960 desktop viewport. Expenses are seeded through the original app state functions. Native confirms are accepted. The list starts with the top two items reversed to give Check Order both correct and incorrect rows. Native drag uses the third item and fourth number. A local 15-second silent solid-color MP4 replaces the demo video. The surrounding text field and focusable article marker test shortcut scope. External icons, fonts and poster images are omitted. No visual grade is assigned.
- Eight equally weighted checks per task include dependent steps. For example, missing Undo can fail four expense checks. A custom confirmation flow can fail a test even if a person could use it. The scorer looks for English button labels or arrow symbols, and checks for position text in a live region without a real screen reader. Delayed updates beyond the waits can score as misses. See score.py for exact predicates. No human preference, accessibility certification or production reliability is implied.
- The first browser pass is primary. The second repeats the same scripts in fresh browser contexts to quantify test variation. Replays use the same engine and machine. They do not increase the independent sample size. One subset of the replays ran while later builds were generating. No model output was selected using its score.

## Reproduction

Use a disposable copy. Keep the existing results intact. Python dependencies are playwright and tiktoken. Install Chrome, Git and FFmpeg. Place the pinned app checkout in apps/vanilla and use the exact local design texts above. Recreate the local media if necessary.

    ffmpeg -loglevel error -f lavfi -i color=c=navy:s=320x180:r=12:d=15 -vcodec libx264 -pix_fmt yuv420p -movflags +faststart clip.mp4

For a browser-only replay use empty results and replay directories and keep the original runs folder. Use monitor.py only with all 96 generated scripts and their metadata or it will wait for the rest. Check flagged scripts before manual replay.

    python score.py original
    python monitor.py
    python analyze.py
    python verify.py

To generate new outputs, use an empty runs folder and run python generate.py first. This step requires authorized hosted Codex access. The model output can change over time. analyze.py refuses to unmask incomplete sets and checks all prompt, code, scorer and frozen package hashes. Build identifiers encode only app and randomized execution order. No secret key protects the assignment. Blinding here means a deterministic scorer separate from the experiment manifest. The protocol is locally hashed and has no independent registry timestamp.
