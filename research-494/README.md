# UX Instinct 2.18.29 candidate

[Study 492](http://127.0.0.1:48731/492/Revision) tested replacing and retyping identical words in another tab while Send was held. The [matched fix](http://127.0.0.1:48731/493/Review) required a valid recorded press on pointer clicks while keeping keyboard activation independent. These studies used older frozen apps and a separate patch. They do not demonstrate adoption of the new wording by a model.

The focused messaging route now warns against using the current draft when a pointer click has no matching press. It checks for explicit private or unshared draft requests and preserves advice for private drafts explicitly synced between tabs. These are phrase checks. Mixed or unfamiliar language can still be misclassified. The longer advice is used only if it fits. The compact mixed-app route is unchanged. The optional commands.md reference adds a retyped-draft check and an idle control.

Run pack.py with study 489 alongside, then python -m unittest discover -s release, integration.py UX-Instinct-v2.18.29-candidate.zip and regress.py. All 254 unit tests passed. Disposable project integration passed 13 briefs and four exclusions. Inline output was unchanged on 122 historical briefs, maximum 1,449 characters. A dedicated offline chat with shared drafts probe grew from 627 to 786 characters. The same probe with no shared drafts shortened from 627 to 530.

Archive SHA-256 2b3717650058cf90ce5095f538c2cc41a6ec8745195d09a4a3d78b34027f3fd6. No global installation.
