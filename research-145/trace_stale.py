from pathlib import Path
s=Path('stale.py').read_text().replace("  t.press('Control+a')","""  def snap(step):
   r.setdefault('changes',[]).append([step,t.evaluate('e=>[e.value,e.selectionStart,e.selectionEnd,e===document.activeElement,document.hasFocus()]')])
  snap('click')
  t.press('Control+a')
  snap('select')""").replace('  p.wait_for_timeout(900)\n  assert current(p)==value',"""  snap('insert')
  p.wait_for_timeout(900)
  snap('settled')""").replace("'.stale'","'.detail'")
exec(s)
