# Workshop form • guide availability and cursor recovery

[Compare project setups](Review.html) · [Compare return to the caret](Resume.html)

Each model received the same synthetic registration form and a request to resume work after stepping away. The ordinary task never named a skill. Run these pages locally. The application uses simulated storage in a sandboxed frame. The separate automated browser tests used native local storage and fresh contexts with external networking blocked.

## What ran

The initial attempt required the agent to read index.html. Its shell commands failed in this host. No code was captured from the first attempt. A retry and isolated title-reading probes also failed. Those attempts cannot tell us whether the model would have used a portable skill with a working command runner.

The subsequent experiment supplied the same HTML inline in all conditions and used independent temporary projects. Both models received the plain setup, a project with a portable skill available, and a project with a 22-topic guide in AGENTS.md. The order was reversed between models. Plain outputs are shared between two comparisons. One generation per setup and model.

Only the project-instruction condition requested a diagnostic line after the HTML. Both models emitted the expected signal for reentry, edits and submission. No local skill-read or router commands were observed in either portable run. The diagnostic line tests project context loading. It also asks the model to select IDs, so this cannot establish spontaneous skill discovery. Neither project nor portable condition used a separate classifier service.

## Results

All six forms restored partially completed text, retained answers in both fields, cleared after a simulated registration, and started without focusing a text field. None restored selection offset 4 when tabbing into the second field after reopening. The app restored the answer but typing appended the words at the end.

A follow-up added one paragraph about the active field, selection and an intentional return action to the project guide. Both models implemented a contextual Continue action. At 390 and 1280 pixels, each placed the caret at offset 4 in the second answer after reopening. Inserting “and blue ” produced “Red and blue triangles on cream”. Both cleared the saved answers after registration. The interactive replay also passed insertion at both widths. No physical phone keyboard was tested.

The follow-up is an exploratory result from one form, with the same case that motivated the instruction. The original project version appears again in the follow-up. Test another domain before treating it as a general gain. The study signals and model requests are absent from the 2.15.0 preview.

## Recheck

Run test.py and caret.py with Playwright and Edge in a fresh copy without the cached .results and .caret measurements. Run replay.py to check the interactive version. These tests use only synthetic answers. The hosted generation scripts are separate.
