from pathlib import Path
s=Path('test_tabs.py').read_text()
s=s.replace(" b.close()\n if mode!='serial':a.close()"," a.close()\n b.close()").replace("['normal','serial','freeze']","['reverse']").replace("['radio','folio']","['folio']")
Path('reverse.py').write_text(s)
