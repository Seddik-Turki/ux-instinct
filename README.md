# UX Instinct

Teach AI agents how users intuitively expect software to behave, even when those behaviors were never explicitly requested.

A 3D viewer can look finished and still feel awkward when pressing **F** does nothing. A chat can look beautiful until rotating a phone hides the last line of a draft. UX Instinct helps coding agents catch those moments while leaving visual decisions to your design system.

[Install guide](research-532/release/INSTALL.md) · [Skill](research-532/release/ux-instinct/SKILL.md) · [Sources](research-532/release/SOURCES.md) · [Study protocol](research-530/protocol.md)

## Try it locally

Clone this repository and use Python 3.10 or newer. From the repository root, preview which guidance a brief activates offline.

~~~sh
cd research-532/release
echo "Build a team messenger with message search" | python package/route.py inline
~~~

Choose one way to use the skill.

- **Portable** — Copy the entire [ux-instinct folder](research-532/release/ux-instinct) into your agent’s skills directory, including references and scripts.
- **Automatic activation in Codex** — From the same release directory, run `python install.py "/path/to/project" --inline`. Review the project hook in `/hooks`. To remove it, run `python install.py "/path/to/project" --remove`.

Keep your design skill enabled. Try a normal product brief and inspect the resulting interactions. For example, check whether a fullscreen shortcut still lets someone type the letter in a text field.

## Judge the design yourself

From the repository root, run the local review server.

~~~sh
python review-hub/server.py --open
~~~

Open [the eight blind pairs](http://127.0.0.1:48731/530/Review). Pick the design you prefer first, then try both apps and record each outcome. Use the standalone view to judge full-size layouts. Submit saves to a local SQLite database under `review-hub/private/`. No hosted model calls are needed for review.

The gallery compares **2.18.40** with an unassisted baseline on Sol 6.2 and Astra 6.3. Two apps × two models × two repetitions × two conditions produced 16 builds. The [2.18.41 candidate](research-532/README.md) followed that study and has yet to be tested in a fresh blind comparison. Automated checks cannot establish a human design preference.

## Development

Run `python -X utf8 -m unittest discover` from `research-532/release` to test the candidate. From the repository root, `python research-536/test.py` tests scoring with simulated ballots.

The numbered research directories preserve experiments, tooling and notes. Begin with [the current package](research-532/release), [the browser checks](research-534/README.md) after voting, or [the earlier project history](HISTORY.md). Historical links may refer to local downloads, screenshots and generated galleries omitted from Git. The raw research corpus, private ballots and hosted execution logs remain local. Historical generation scripts can incur charges if run.

## Archive

[Download the 2.18.41 candidate](research-532/UX-Instinct-v2.18.41-candidate.zip) or [inspect the exact 2.18.40 build used in the gallery](research-530/UX-Instinct-v2.18.40-candidate.zip). Older blind rounds [518](http://127.0.0.1:48731/518/Review), [519](http://127.0.0.1:48731/519/Review) and [522](http://127.0.0.1:48731/522/Review) are also available while the local server runs.

The top-level skills directory is an early prototype. Use the current release linked above. Some early launch scripts depend on private local session identifiers and are omitted. The dashboard study includes [Shadcn Admin’s MIT notice](field/dashboard/LICENSE).
