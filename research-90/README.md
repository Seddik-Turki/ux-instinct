# Overlapping drafts · Study 90

Use the local hub for Submit votes. Offline copies keep only local ballot storage and optional export.

- http://127.0.0.1:48731/90/Review compares plain and experimental Quire editors.
- http://127.0.0.1:48731/90/Revision compares the previous 2.17.2 reminder with experimental guidance.
- http://127.0.0.1:48731/90/Messages compares plain and guided Signal Room drafts from study 84.

Each comparison reopens real browser snapshots, with randomized sides. Vote before revealing. Quire 2 includes an After restore scenario captured after accepting a native restore dialog where available. Native dialogs are unavailable within the sandboxed gallery. Quire 1 may have expandable version text. Scenarios share a ballot per pair.

## Procedure

Two tabs opened the same manuscript or empty Studio draft. In B, Edge simulated IME composition of みなと using browser protocol commands. The test verified three trusted composing input events. A wrote Cobalt 481 at the start of its text. B confirmed 港 or canceled. Both tabs closed, B first. A fresh tab supplied the replay. These are simulated inputs. No physical IME or human votes were used.

For confirmation, both complete committed bodies must be reachable after reopening. The missing body must be readable in an expanded version or actually restored. Storage alone earns no credit. Cancellation requires the other tab's text as the active body without provisional characters. The apps intentionally differ in their initial story content.

## Findings

Both new editors made both complete confirmed drafts reachable. Astra provided expandable version text and Sol supported restoration. The previous Astra editor kept both in storage but only one was reachable through the tested interface. The previous Sol editor exposed a recovery version. Both plain editors lost an edit. After cancellation the new Sol app showed the old text, with the peer edit retained separately. Both new editors passed the separate-document and earlier composition and version regression checks.

Neither guided messenger preserved both competing drafts after confirmation. Both restored the local confirmation and lost the competing draft. One restored the other tab's draft on cancellation. Plain messengers restored neither draft. These are unsent drafts, distinct from the successful cross-room sent-message checks in study 89.

One generation per model and condition, using gpt-6.2-astra and gpt-6.1-sol. Two new Quire outputs received the experimental hint through a local adapter. Historical outputs were reused from studies 82, 83, 84 and 89. This remains a research candidate. No installed skill was changed.
