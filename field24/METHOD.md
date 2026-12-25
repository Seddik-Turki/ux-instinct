# UX Instinct 2.4 · Frozen trial protocol

## Freeze and blinding

1. Review the weak messaging and viewer behaviors in the previous trial. Improve scoped attachments, pending sends, IME, history anchoring, return from quotes and short-window layout. Unify fullscreen paths, distinguish presentation mode, preserve input ownership and restore the whole camera after interrupted gestures.
2. Freeze the package before authoring any app. The complete ZIP SHA-256 is `1cb0481bbfa7b6a0274e06af6325220922212c3a26492a653a739ca71eebf014`. The file hashes and UTC timestamp are in frozen.json. No subsequent skill or selector edits were made.
3. A fresh ephemeral GPT-6.1 Sol session received only a general task to write new briefs across messaging, 3D and unrelated productivity domains. It saw no skill, code, probes, previous rubrics or generated apps. author.json records the author instruction and all eight briefs. The new apps are synthetic. They intentionally exercise the two target domains. This tests transfer to new briefs within those domains.
4. Use every supplied brief verbatim. Predefine four checks per scenario in holdout.md, then lock the job list, original inputs, reviewer prompt and A/B mapping before any generation. Rubrics were authored with knowledge of the skill's objectives. This is a blinded comparison on new briefs, not an independently designed or population-representative usability study.
5. Generate three independent builds for each model, brief and arm. Each of 48 pairs has the same app, requested model and repeat label. Repeat labels are not synchronized generation seeds. Order and side assignment use a fixed shuffle. Both sides use the same generic HTML format wrapper and their own simulated data implementation. There are no design references in either arm. Code generation used ephemeral read-only Codex sessions, empty working directories and ignored user configuration. The skill arm receives only what the deterministic router adds. No testing or repairs are fed back to the builders.

## Activation

The portable package still supports normal skill discovery. This trial measures the automatic UserPromptSubmit route via its exact text prefix. It does not measure how often an unaided model opens SKILL.md. The installer was exercised in a temporary directory and removed. The installed handler was invoked with both the first paragraph and the actual input for each scenario. Its output was matched to all 96 job hashes. No hook was installed in a user project.

Allot and Portion matched nothing, so each request in these two conditions was identical. These are noise controls. For comparisons of effects, use the six targeted apps. The trial compares with vs without 2.4. The previous benchmark used different applications and cannot establish a numerical improvement over 2.3.

## Three measurements

- **Implementation assessment.** A separate GPT-6.2 Astra session received only each synthetic HTML file and its four criteria, with no model, paired output or condition label. It classified source support as supported, missing or uncertain. Only supported earns credit. A pair win means more supported criteria in the enabled arm. Individual reasons are exposed in the evidence explorer. One reviewer model also being a generator may introduce bias.
- **Browser observations.** Edge loaded every build in isolated contexts under the same origin policy and network blocking. The initial sizes were 1280 × 800 and 375 × 720. Scripts exercised real controls with synthetic inputs and fresh state. Selected checks also use 375 × 320. Source review and runtime evidence stay separate because the tests measure different aspects. The harness adapted to DOM variations and retried timeouts. Generated apps were never altered to pass.
- **Preference.** The deck hides sides until reveal and stores votes separately. CSV exports and source files include the key. No prior vote is reused or predicted.

## Reading the runtime diagnostics

Messaging probes switch between named conversations with different drafts. File tests set a local fixture in an actual file input, check the name or FileList, switch threads and return. A retained hidden picker can count as a mismatch even if the visible chip is correct. Keyboard probes use Shift+Enter, a synthetic composing event and Enter. The short layout probe hit-tests control centers, not a physical mobile keyboard. Quote navigation checks the visible target ID and the originating ID on return. A different markup convention may evade the detector.

For viewers, F must enter and leave browser fullscreen. A separate control is clicked to verify native entry. The browser then cancels a drag via pointercancel and compares screenshots before a stray move and a fresh drag. An unstable idle image is inconclusive. Reset compares the pixel hash before orbit and after reset, so an overlay change can cause a mismatch. Code review separately checks pivot, pan, zoom and model preservation. Numeric controls merely test visible change and invalid numeric output.

Open the A/B deck before reading the key. Local HTML uses temporary storage and a fallback for history changes blocked by the sandbox. The extracted loopback review supports real reloads and origin-specific storage. Use synthetic data only. To audit the evidence archive, extract the skill ZIP into release and restore .html extensions to reviewed generated files stored as .html.txt. Rerunning report.py uses local saved observations. Hosted access is needed only for generation or new code reviews.

## Harness follow-up

The picker probe was repeated across all messaging clients. When possible it starts at the visible Attach control so the app can capture its current thread before the file input changes. Where an app has a file input but no recognized picker trigger, the test uses the input and records the path. A separate dialog is closed with Done where applicable. Early hidden-input bypass errors and ambiguous quote targets are preserved in initial observations, excluded from the final rollup. Quote detection prefers the first ID in a link to avoid selecting a later reply that repeats the quoted phrase.

An additional viewer check captures the render surface at rest, after Shift-drag, after wheel zoom and after the camera reset control. A detection requires both changes and an exact return to the initial pixels. This does not prove a specific pan gesture is supported. The idle image must first be stable, otherwise the result is inconclusive. This exploratory check was added during testing and does not change the four frozen assessment criteria.
