# UX Instinct · the triage desk

[Compare the screens](Before-After.html) · [Install the 51-topic edition](release/INSTALL.md) · [Download the skill package](UX-Instinct-Field.zip) · [Check-level data](checks.csv) · [Reviewed dashboard patch](tasks.patch)

The test application is [Shadcn Admin at de00d9a](https://github.com/satnaing/shadcn-admin/tree/de00d9aecf83d50a2aba9770fdf25c4811b39281), an MIT-licensed React, Vite and TanStack Router dashboard by Sat Naing. We exercised the real Tasks route, UI components and client navigation. It ships with synthetic data and simulated operations. No customer accounts, production system or persistent backend took part.

## What changed for a support lead

- Type invoice, narrow the query to TASK-12345, then go Back. The original URL returns to invoice while the control and row still show TASK-12345. The reviewed route restores the query and ten matching rows together.
- Select a ticket, filter it out and clear the filter. With page-local selection the ticket stays unchecked. A pending update cannot clear a newer selection, even when the same ticket is selected again.
- Start deleting, type DELETE, cancel and reopen. The reviewed dialog requires new confirmation. The test never submitted a real deletion.
- On phones and narrow content areas, read the whole title and priority in stacked rows. This trades row density for readability. The selection toolbar sits above the list. The first pass still clipped priority at 768px with the sidebar open. The revised layout responds to content width.

## Results

Each ordinary build faced 23 checks at 390 and 1,360 CSS pixels. Each functional score combines both widths. The original dashboard passed 32/46. Tests included filtering, history, keyboard recovery, cancellation, a two-second simulated completion and preservation of the new selection.

| Design input | Alone | Guided draft | Type repaired | Alternate wording |
|---|---:|---:|---:|---:|
| Anthropic Frontend Design | 32/46 | 46/46 | 46/46 | 33/46 |
| Vercel Web Interface Guidelines | 32/46 | 46/46 | 46/46 | 20/46 |
| Both | 32/46 | 44/46 | 44/46 | 41/46 |

Vite rendered all first drafts. All three guided drafts failed strict TypeScript checks. The three design-only builds passed. The separate type repairs in typed.py fixed use of unsupported Object.hasOwn, overly broad router types and element types. They preserved all browser scores. The single-file scope encouraged workarounds such as observing DOM mutations. The combined version left the confirmation phrase intact after cancellation.

A second, experimental guidance variant added compiler advice. Two of three fresh drafts passed TypeScript. Behavior regressed. Its total of 94/138 includes 28 unreached checks scored as failures after obstructions or navigation errors. The Vercel version used an internal route ID as a public path. Two other drafts put the toolbar over seven button centers each at desktop width. These results support keeping browser and compiler verification separate. We retained the better-performing guidance with the verification checklist and occlusion probe. This is development-set selection, not a blind estimate.

The reviewed version builds on the combined type-repaired candidate with manual changes across seven files. It passed strict project compilation, production bundling and 46/46 ordinary checks. This version is a separate engineering result. Its 10,000-ticket stress test passed 72/72 compared with 50/72 for the original. The same 18 checks ran at 320, 390, 768 and 1,360 pixels with dark mode at 320 and 768. This is client-side data volume, not concurrent server load. Ten timed queries per width include automation overhead. See the report for medians. The measurements do not establish a production speedup.

## Integration and evidence

The model received the same upstream source files and support-lead brief under [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design), [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md), and both. Each document was supplied in full as design reference material, with a shared output contract. The tests did not measure native skill discovery, external tool use by those skills or approved-hook behavior. Use release/pair.py with local Markdown files to compose references explicitly. The project hook can coexist with existing design tools. The portable skill includes a separate dashboard checklist. Use only one installation method.

The brief appears in experiment.py. Hosted gpt-6.2-sol at low reasoning effort generated one replacement component per condition in fresh read-only sessions. Of twelve responses, three intended treatments received no guidance because “No backend changes” falsely triggered the old exclusion. Files ending -ux preserve those invalid runs. They were excluded before testing. The router now distinguishes this phrase from backend-only requests. The experiment kept the original three design controls and regenerated three correctly activated drafts (-active). Three later alternative drafts (-release in the research files only) tested compiler wording. Each arm has one generated implementation per host. Results are sensitive to sampling, task wording and the selected fixture.

verify_router.py verifies prompt and response hashes, the 50 earlier task activations, reference composition and 1,000 local lookups on ten repeated requests. release/test_router.py exercises a temporary hook installation, all 51 named topics, exclusions and removal. These tests do not measure activation accuracy on arbitrary requests. The human-readable study uses local captures with the intended Inter typeface. Some raw early checks used a fallback font before the local font mapping was corrected. The browser results repeated after type repair with Inter.

## Reproduce from the research folder

Open Before-After.html directly for the offline comparison. With this workspace's production builds present, run python demo.py and visit http://127.0.0.1:48761/tasks and http://127.0.0.1:48762/tasks for the two interactive queues. Stop with Ctrl+C. The comparison uses only the local machine.

For a clean checkout use Git, Node 24, npm 11, Python 3.10+, Chrome and Python Playwright. No model usage is necessary to replay the recorded scripts. Run the following from the extracted field directory. The pinned fetch script downloads public design references and the Inter font for local use only.

    git clone https://github.com/satnaing/shadcn-admin.git dashboard
    git -C dashboard checkout de00d9aecf83d50a2aba9770fdf25c4811b39281
    python setup_dashboard.py
    python fetch.py
    python bundle.py original final
    python large.py
    python trial.py original final
    python stress.py original-large final-large
    python demo.py

For the design trials, run python bundle.py followed by the desired variant names without the .tsx extension. Use python trial.py with the same names. Review generated scripts before running them. To replay the original experiment with new hosted generations, use a separate copy with an empty variants folder. Run experiment.py, active.py, release_run.py and typed.py in order. These calls consume hosted usage. Do not overwrite the reference study. To apply the reviewed changes in a separate clean upstream checkout use git apply with tasks.patch from the checkout root.

The archive excludes downloaded design documents, node_modules and generated app bundles. It includes upstream license terms, source changes, screenshot evidence, logs of check outcomes and the test code. The original open-source dashboard remains under its own license.
