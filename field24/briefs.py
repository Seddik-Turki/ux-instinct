from pathlib import Path as P
import json
a=json.loads(P('author.json').read_text(encoding='utf8'))['data']
chat=['Leave a draft with text and an attachment in one conversation, work in another and return. Both text and file belong only to the original conversation.',
'Follow a quoted message to its original by ID, then use an available return action to resume at the invoking message.',
'Send to a chosen group. The posted record retains its destination and file when switching discussions and does not appear in an unrelated discussion.',
'While composing, Enter sends a nonblank message, Shift+Enter inserts a line break and Enter during IME composition does not post.']
view=['With the scene focused, F and a visible fullscreen control use a common fullscreen path. Typing in an input does not trigger it.',
'Start an orbit gesture then cancel the pointer. Further moves do nothing until a fresh gesture. The new gesture works.',
'Pan off center and zoom. A reset restores the original viewing direction, zoom or distance, and pivot without reverting model changes.',
'Change a selected feature or annotation. Select another feature or object then return. The edit is retained on the intended target only.']
extra=[['Editing an award updates the allocated and remaining totals together without changing the comparison scenario.',
'An allocation above the spendable limit is identified or prevented with an understandable constraint.',
'Restricted balances cannot silently fund an ineligible initiative. The restriction is reflected in the visible plan.',
'While editing an amount, an empty or invalid draft cannot silently corrupt the saved scenario or show NaN.'],['Changing the desired yield scales ingredient weights proportionally and preserves the source formula.',
'Applying the named substitution updates the affected quantity and resulting totals once. Switching away and back does not compound the change.',
'The comparison makes units explicit and separates pre-loss mass from final output. The loss is applied once.',
'A zero or invalid yield cannot produce infinite or invalid per-portion values or silently destroy the base recipe.']]
s='# Fresh application trial\n\nOnly the fenced text is the user brief. Each check starts fresh. A supplied reset is not required.\n'
for i,v in enumerate(a):
 rules=chat if i<3 else view if i<6 else extra[i-6]
 fence=chr(96)*3
 s+=f"\n## {i+1:02} {v['name']}\n\n{fence}text\n{v['brief']}\n\n{v['data']}\n{fence}\n\n<details><summary>Reviewer only</summary>\n\n"+'\n'.join(f'{n+1}. {q}' for n,q in enumerate(rules))+'\n\n</details>\n'
P('holdout.md').write_text(s,encoding='utf8')
