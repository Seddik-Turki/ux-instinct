from pathlib import Path
s=Path('keys.py').read_text().replace("folder=Path('captures')","folder=Path('alternate')").replace("modes=['held','empty']","modes=['canvas','button']").replace("if mode=='held':","if True:").replace(" p.keyboard.press('Control+z')", """ assert p.locator('#undo').is_enabled()
 if mode=='canvas':
  p.locator('canvas:visible').first.focus()
  p.keyboard.press('Control+z')
 else:p.click('#undo')""").replace(" p.keyboard.press('Control+Shift+z')"," if mode=='canvas':p.keyboard.press('Control+Shift+z')\n else:p.click('#redo')")
exec(s)
