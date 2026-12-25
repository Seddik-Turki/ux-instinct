from pathlib import Path
s=Path('../review-hub/fullscreen_test.py').read_text()
s=s.replace("for w in [1280,390]","for w in [390]").replace("6200","30000").replace("'/Review'","''").replace('if editing:draft.fill(\'Keep this\')','editing=False').replace("Path('fullscreen-check-'+sys.argv[1]+'.json' if sys.argv[1:] else 'fullscreen-check.json')","Path('narrow.json')")
exec(s)
