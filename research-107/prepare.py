from pathlib import Path
import sys,json,subprocess
src=Path('../research-106')
for f in ['study.py','guard.py','overlap.py','timing.py','scout.py','reopen.py','run.py','supplement.py','restart.py','brief.txt','candidate/library.json','host.py','integration.py','coverage.py']:
 s=(src/f).read_text(encoding='utf8')
 if f=='coverage.py':s=s.replace('[101,106]','[101,107]')
 if f.endswith('.py'):s=s.replace('recoverable','compact')
 if f=='overlap.py':
  s=s.replace('def item(name):',"""longform=work.parent/'research-106'
cfg.update(read(longform/'selectors.json'))
def item(name):
 if name.endswith('recoverable'):return longform/'outputs'/(name+'.html')""").replace("('compact','durable')","('compact','durable','recoverable')")
 Path(f).write_text(s,encoding='utf8')
s=(src/'candidate/route.py').read_text(encoding='utf8')
start=s.index('   if mixed and re.search(',s.index('Retire its composer'))
end=s.index('   return (stage+',start)
snippet=r"""     if re.search(r'\b(?:saved versions|version history|earlier versions)\b',msg,re.I) and not re.search(r'\b(?:(?:no|without|disable|omit|exclude|avoid|never|no need for|do not|don.t) (?:a |any |allow |support |include |a way to |the ability to )?(?:saved versions|version history|restor\w*|earlier versions|rollback|revert\w*)|(?:view|preview|read)[ -]only|cannot restore|versions? (?:for )?(?:viewing|preview) only)\b',msg,re.I):
      cue=('Scope undo and redo to the focused field per room, even with empty history. '+history+
           'Test browser undo and Ctrl/Cmd+Z with Shift redo. Keep selection. Exclude IME preedit. Use addEventListener for compositionend and save confirmed text immediately without blur. '
           'Preview versions. Archive current notes before restoring in one undoable edit. Reopen and verify both versions and untouched chat. '
           'Across tabs persist changed field keys only, even on close. Give each message a unique ID. '
           'Send only the visible draft revision at press or keyboard activation. Never swap drafts on blur or between pointerdown and click. '
           'After success retire that composer and clear only that revision. Persist latest unsent text by stable room ID, never session or tab ID. Keep newer revisions. Close all tabs and check drafts in a fresh tab. '
           'Queue once per room and revision. Allow intentional repeats. Test offline reconnect and a held click. Never mix rooms or revive sent drafts.')
"""
s=s[:start]+snippet+s[end:]
Path('candidate/route.py').write_text(s,encoding='utf8')
q=Path('brief.txt').read_text(encoding='utf8')
def inline(msg):
 output=subprocess.check_output([sys.executable,'candidate/route.py','hook-inline'],input=json.dumps(dict(prompt=msg)),encoding='utf8')
 return json.loads(output)['hookSpecificOutput']['additionalContext']
hint=inline(q.strip())
print(len(hint),len(inline(q.replace('standalone',''))))
Path('proposed.txt').write_text(hint,encoding='utf8')
Path('protocol.md').write_text('Shorter follow-up on study 106. Same synthetic prompt and one fresh automatic run each for Sol and Astra. Plain, 2.17.10 and long-form builds historical. No editing generated apps or quality retries. Verify current and restored version previews after reopening, untouched draft, undo and redo. Recheck send identity and draft recovery at 0, 125 and 250 ms twice, offline behavior, editing and interruption recovery. Keep the 1450-character ceiling and existing unrelated routing behavior.',encoding='utf8')

