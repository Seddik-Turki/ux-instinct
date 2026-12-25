from repair import *
updated=lab/'updated.html'
raw=get(app)
a='if (!cancelled && document.activeElement === input) return;'
b='    if (input.value !== value) mount(value, focused);'
assert raw.count(a)==raw.count(b)==1
raw=raw.replace(a,"if (!cancelled && document.activeElement === input && field !== 'description') return;").replace(b,"""    if (input.value !== value) {
      const old = input.value, start = input.selectionStart, end = input.selectionEnd, dir = input.selectionDirection;
      const live = focused && document.hasFocus();
      mount(value, live);
      if (live && field === 'description') {
        let prefix = 0, tail = 0;
        while (prefix < Math.min(old.length, value.length) && value[prefix] === old[prefix]) prefix++;
        while (tail < Math.min(old.length, value.length)-prefix && old[old.length-tail-1] === value[value.length-tail-1]) tail++;
        const map = i => i <= prefix ? i : i >= old.length-tail ? i+value.length-old.length : value.length-tail;
        input.setSelectionRange(map(start), map(end), dir);
      }
    }""")
updated.write_text(raw,encoding='utf8')
updated.with_suffix('.json').write_text(json.dumps(dict(source=source,output=sha(updated.read_bytes()))))
if __name__=='__main__':
 exec(get(lab/'native.py').replace('for f in [app,patch]:','for f in [updated]:'))
