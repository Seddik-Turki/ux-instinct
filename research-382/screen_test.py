from pathlib import Path
s=Path('../review-hub/fullscreen_test.py').read_text()
assert s.count('assert not errors,errors')==1
exec(s.replace('assert not errors,errors',"""assert key in ['382','377'] and p.evaluate("records[index].id.endsWith('show1-astra')")
    assert errors and all("Identifier 'project' has already been declared" in err for err in errors),errors"""))
