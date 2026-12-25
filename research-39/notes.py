from read_manual import *
def manual(i):
 url,s=load(i)
 return url
data=json.loads((root/'index.local.json').read_text(encoding='utf8'))
old=json.loads((root.parent/'research-28/language/guide-index.local.json').read_text(encoding='utf8'))
urls={x['url'] for x in old}
new=sum(x['url'] not in urls for x in data)
counts={k:sum(x['counts'][k]>0 for x in data) for k in patterns}
s=f"""# Round 39 · Working notes from public manuals

The index scanned 4,884 distinct archived documentation URLs across nine projects. It found {len(data)} candidate pages, including {new} outside the previous filename-based list. Counts overlap. These are retrieval candidates. Only the sources linked below were used for these recommendations. Search matches alone can include unrelated work, such as coauthor synchronization matching a search for accepting revisions.

| Candidate family | Pages |
| --- | ---: |
| Sending | {counts['send']} |
| Reply context | {counts['reply']} |
| Recovery | {counts['restore']} |
| Review | {counts['review']} |
| Selection and framing | {counts['3d']} |

## Preserve the binding

[Zulip's send-key guide]({old[201]['url']}) and [Mattermost's preferences]({manual(387)}) show opposite initial choices for plain Enter. Mattermost also allows users to add a modifier to reduce accidental sends. This makes the existing send hint, product setting and handler the strongest evidence for a revision. Verify the behavior after window resizing and during composition. Changing how much space the editor has must not change what the same keystroke does. Avoid adding a settings panel to solve this in a small app.

## Keep the target as well as the text

[Zulip's quote guide]({manual(394)}) links a quotation to its original message. Test two messages with the same body. Quote the second, switch channels and return. Follow the quote to the correct original. If the target is unavailable, keep the draft and avoid redirecting to another message with similar text.

## Separate a write failure from a competing edit

[Obsidian’s sync troubleshooting guide]({manual(523)}) offers automatic reconciliation or preservation of a conflicting version. [VS Code’s merge workflow]({manual(323)}) gives the person a choice when changes compete. The project hypothesis is to compare a draft with the version from which it began. If the stored revision has changed, reconcile independent edits or retain the competing copy before reporting success. An exclusive write lock by itself cannot determine what a stale textarea means. Reserving a conflict UI for a real collision protects the resting design.

## Decide what is selectable

[PlayCanvas entity picking]({manual(512)}) distinguishes object collisions from a rendered selection pass and describes omitted objects allowing hits farther back. [The scene picker]({manual(539)}) supports asynchronous reads. Test stale pointer responses after navigation and an intervening selection. An item with disabled selection may deliberately allow selection through it. Preserve the product's policy. Test it separately from ordinary occlusion.

## Evidence boundary

Source text remains in the local archive. The index keeps URL and digest references. The named guide pages reflect archived product versions. The actions above are proposed checks for UX Instinct, separate from claims about third-party products. No published complaint counts are inferred.
"""
(root/'Manuals.md').write_text(s,encoding='utf8')
print(len(data),new)
