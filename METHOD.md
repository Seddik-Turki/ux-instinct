# Benchmark notes

## Scope

The 40-build dashboard screen is the primary experiment. Each fresh Codex CLI 0.178.0-alpha.5 session generated JavaScript for the same HTML and service contract. The model was gpt-6.2-sol with low reasoning, read-only sessions, no generation tools or repair, the same 300-second process timeout and the model's default output limit. The common shell controlled layout, identifiers, records and interaction surfaces. This measures implementation of behavior within constraints. It does not measure making a full dashboard from a blank page. Model seeds were unavailable. Three workers consumed the randomized schedule. The supplied task, grading code, skills, excerpt hashes and block order are in [the freeze](results/freeze.json). The lock is a local record, not a third-party preregistration.

The same CLI account and ambient skill catalog were used throughout. Bare means no supplied design prompt. Pro means relevant UI UX Pro Max guideline fields. Flow means UX Flow Skills excerpts. Both means Pro followed by Flow. Generic appends a short reminder. Matched appends a detailed checklist tailored to the same behaviors. Combined appends UX Instinct and the records guide. Instinct provides only that companion. The two long add-ons were 736 and 740 tokens by o200k_base. CLI input counts include overhead and may differ. No dollar price was returned. The prompts specify neither UX Instinct's rules nor individual hidden assertions in the common task. The common contract does mention a lost acknowledgement and idempotency support. Those are prompted implementation constraints.

## What counts

The primary outcome is the average fraction of passed pairs per build. Each pair needs both observations. Script errors, timeouts and unavailable actions earn no missing credit. The seven separate core checks are first page IDs, case-insensitive search, filter, second page, detail, archive set and save. Read [the exact tests](bench/dashboard.py) for thresholds. First and second observations are separate in [the CSV](results.csv).

| Pair | First observation | Second observation |
|---|---|---|
| History | Back restores page two and Blue records | Forward reopens Case 75 |
| Reload | Reload restores that filtered page | A refined search reveals Case 127 |
| Focus | Focus enters detail | Back returns focus to visible invoking button |
| Page selection | Current page selects twenty | Deselecting one gives nineteen and mixed state |
| Selection boundary | After changing team and selecting another row, count is one | Archive touches only the new selection |
| Draft | Return restores the original draft | The other record starts clean |
| Repeat | Two quick save attempts cause one request and commit | A new edit commits separately |
| Recovery | Input remains, retry enabled, status present and no commit after rejection | A retry commits the text once |
| Late save | The prior write finishes without overwriting another record's input | The second record's feedback stays stable and saving remains enabled |

A separate observation tracks resubmission after a lost reply. The page can sometimes legitimately permit a second unchanged save. Treat this as a risk signal. The fixture stores data in memory, so it cannot validate durable storage across full page reloads. Mocked delays and polling windows on one Chrome installation may produce timing errors. A status element with any text passes the original status predicate, even if that text is unhelpful.

## Validity checks

The supplementary [audit script](audit.py) replays two situations for every dashboard in fresh contexts and records visible detail text and dismissed confirmation messages. It accepts alternate visible error locations in the secondary analysis. The primary results remain frozen. Sensitivity tables also omit draft and late-save checks, where a confirmation can block navigation, and selection boundaries, where a product may deliberately retain selections across filters. These choices were made after observing outputs. They cannot support a confirmatory claim.

The [transfer plan](transfer-plan.json) covers each of five host contexts with and without the input guide, twice per condition per task. In addition, two static pages check for unwanted shortcuts. Host excerpts are task-specific. Impeccable and Vercel supply hardening and review text during generation. Their actual audit commands were not executed. The media and editor fixtures share a shell. The editor uses a stub for framing. F is a chosen convention for an immersive viewer and does not represent a universal requirement. No video decoding or 3D rendering is measured.

Native discovery probes run separately in fresh Git projects with the project skill present. Hosts remain supplied as text. The prompts allow reads of local skill files only. Auto means no explicit name. Explicit means a dollar mention. A missing command trace cannot prove that metadata was ignored. The inline packaging trial followed an unsuccessful modular reference read. It is exploratory and cannot establish a reliable activation rate.

## Boundaries

Automated tests ran against generated local fixtures. No real user interviews, production changes, external publication, blind human grading or formal accessibility certification took place. No visual quality, developer preference, physical-device input or improvement across other models is inferred. The primary decision rule called for at least ten points over the stronger comparison plus held-out confirmation. A tie with the matched checklist is a reason to distribute the reusable guidance and tests without claiming inherent superiority for the skill format.
