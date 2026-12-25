# Interpreting the replay

The frozen candidate changed the guidance for conflicting edits. The routed check asks the agent to keep the stored version intact, place local work in a separate copy and verify distinct text. Folio used 1,445 characters of routed interaction guidance. Full app generations vary between runs. A matched replay can reveal recurring problems but cannot attribute a change to one phrase.

A successful conflict case requires both edits to be available after closing both tabs and the primary to stay unchanged after inspecting another version. Timing is measured separately. A trial can have two stale tabs while the first save still precedes the second input. The supplemental delay postpones Web Lock requests by 350 ms and preserves native lock exclusion. It leaves synchronous writers untouched.

## Outcomes

The fixed general revisions scored 4/12, 2.13.8 scored 11/12 and 2.13.9 scored 9/12. The newer candidate produced three working revisions that each passed all three checks. Its second Sol revision never started. Node syntax checking flagged an unexpected closing parenthesis on line 84 of the inline script. Independent Edge launches at both widths failed in the same way. The unedited app is in the main gallery and counts as three failures. It produced no recovery state, so only six order-specific comparisons exist. No delayed run was possible for that output.

One Sol revision opens a list of copies before showing the text. One Astra revision opens the alternate version first and offers the original in its navigation. preview.py uses the actual saved data to inspect the other text and verifies that every stored value remains unchanged. Original observations are retained. The three functioning revisions preserved both texts in all six delayed checks with confirmed overlap.

This small diagnostic does not separate wording effects from ordinary generation variance. Keep 2.13.8 as the preferred test baseline. The single-file harness prohibits model tool use, so these generated revisions did not receive a build-and-repair pass. An execution-capable environment should verify startup before handing off an app.
