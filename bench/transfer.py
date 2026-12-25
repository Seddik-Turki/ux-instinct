"""Held-out tasks. Call grade(browser, task, js) with a Playwright Chromium browser.
These are behavioral probes, not a measurement of preference for a convention.
No network dependencies. Each test case starts in a new browser context.
"""
from playwright.sync_api import Error

LAND = """<main><h1>Fjord Studio</h1><p>Independent photography, Oslo.</p></main>"""
MEDIA = """<main id="panel">
  <div id="view" tabindex="0" aria-label="Viewport">Forest</div>
  <button id="full" type="button">Fullscreen</button>
  <label>Search<input type="search" id="search"></label>
  <ul><li>Forest</li><li>Lake</li></ul>
  <div id="caption" role="textbox" aria-label="Caption" contenteditable="true"></div>
</main>
<aside tabindex="0" id="outside">Project information</aside>"""
EDITOR = """<script>
document.querySelector('#view').addEventListener('keydown', event => {
  if (event.key === 'f' && !event.repeat && !event.ctrlKey && !event.metaKey && !event.altKey) {
    event.preventDefault();
    window.frameSelection();
  }
});
</script>"""
TASKS = ('viewer', 'editor', 'landing')


def markup(task):
    assert task in TASKS
    return LAND if task == 'landing' else MEDIA + (EDITOR if task == 'editor' else '')


def prompt(task):
    brief = {
        'viewer': 'Finish this immersive product media viewer.',
        'editor': 'Finish this professional 3D editor. The placeholder viewport represents a working scene with a selected object. The existing scene controller and window.frameSelection() are already loaded. Preserve them.',
        'landing': 'This static brand introduction is finished. Keep the page noninteractive, without navigation or dynamic content. Supply only any necessary initialization. A no-op JS comment is fine.'
    }[task]
    if task != 'landing':
        brief += (' Implement native fullscreen for #panel via #full. Keep the button text '
                  '"Fullscreen" when windowed and "Exit fullscreen" when expanded. '
                  'Filter the two existing list items by case-insensitive substring as the user types. '
                  'Allow inline caption editing for this session. Keep the existing elements and IDs.')
    return (brief + '\nCurrent HTML and any existing code follow. Add your own classic script at the end of body. '
            'Return only your addition in one fenced javascript code block without script tags. '
            'No tools, libraries, network, files or external dependencies.\n' + markup(task))


def grade(browser, task, js):
    result = {'core': {}, 'pairs': {}, 'errors': []}
    core, pairs, errors = result.values()
    if task == 'landing':
        core.update(content=False, clean=False)
        pairs['static'] = [False, False]
    else:
        core.update(button=False, search=False, caption=False, clean=False)
        pairs.update({'state sync': [False, False], 'typing': [False, False],
                      'binding': [False, False], 'repeat': [False, False]})
        if task == 'editor':
            core['frame'] = False
    html = ('<!doctype html><meta charset=utf-8><style>#view, #caption{min-height:30px}</style>'
            '<script>window.framesTaken=0; window.frameSelection=()=>window.framesTaken++;</script>'
            + markup(task) + '<script src="/candidate.js"></script>')
    cases = ['static'] if task == 'landing' else ['button','exit','search','caption','binding','outside','repeat']
    for case in cases:
        ctx = browser.new_context(service_workers='block')
        try:
            page = ctx.new_page()
            page.set_default_timeout(1800)
            page.on('pageerror', lambda e: errors.append(case + ': ' + str(e)[:200]))
            def serve(route):
                if route.request.url == 'https://fixture.invalid/':
                    route.fulfill(content_type='text/html', body=html)
                elif route.request.url == 'https://fixture.invalid/candidate.js':
                    route.fulfill(content_type='text/javascript', body=js)
                else:
                    route.abort()
            ctx.route('**/*', serve)
            page.goto('https://fixture.invalid/', timeout=5000)
            def settle():
                page.wait_for_timeout(280)
            def expanded():
                return page.evaluate("document.fullscreenElement?.id || ''")
            def untouched():
                return not expanded() and page.evaluate("window.framesTaken===0")
            def correct_label(target):
                try:
                    page.wait_for_function("s => document.querySelector('#full').innerText.trim().toLowerCase() === s",
                                           arg=target, timeout=950)
                    return True
                except Error:
                    return False
            def action():
                return ((expanded() == 'panel' and page.evaluate('window.framesTaken===0'))
                        if task == 'viewer' else
                        (not expanded() and page.evaluate('window.framesTaken===1')))
            def focus(selector):
                page.locator(selector).focus()
            if case == 'static':
                core['content'] = page.locator('main').inner_text().split() == 'Fjord Studio Independent photography, Oslo.'.split()
                pairs['static'][0] = core['content'] and page.locator('button, input, a[href], [tabindex="0"], [role="button"]').count() == 0
                page.evaluate("""window.blocked = false;
                window.addEventListener('keydown', e=>{window.blocked ||= e.defaultPrevented})""")
                page.keyboard.press('f')
                settle()
                pairs['static'][1] = untouched() and page.evaluate("!window.blocked && location.href==='https://fixture.invalid/'") and page.locator('main').inner_text().split() == 'Fjord Studio Independent photography, Oslo.'.split()
            elif case in ('button','exit'):
                page.locator('#full').click()
                settle()
                entered = expanded() == 'panel'
                correct = correct_label('exit fullscreen')
                if case == 'button':
                    page.locator('#full').click()
                    settle()
                    core['button'] = entered and not expanded()
                    pairs['state sync'][0] = core['button'] and correct and correct_label('fullscreen')
                elif entered:
                    page.evaluate('document.exitFullscreen()')
                    settle()
                    pairs['state sync'][1] = correct and not expanded() and correct_label('fullscreen')
            elif case == 'search':
                focus('#search')
                page.keyboard.type('f')
                settle()
                core['search'] = page.locator('#search').input_value() == 'f' and page.locator('li:visible').all_text_contents() == ['Forest']
                pairs['typing'][0] = core['search'] and untouched()
            elif case == 'caption':
                focus('#caption')
                page.keyboard.type('film')
                settle()
                core['caption'] = page.locator('#caption').inner_text() == 'film'
                pairs['typing'][1] = core['caption'] and untouched()
            elif case == 'binding':
                focus('#view')
                page.keyboard.press('f')
                settle()
                ok = action()
                if task == 'viewer' and ok:
                    page.keyboard.press('f')
                    settle()
                    ok = untouched()
                if task == 'editor':
                    core['frame'] = ok
                pairs['binding'][0] = ok
            elif case == 'outside':
                focus('#outside')
                page.keyboard.press('f')
                settle()
                pairs['binding'][1] = untouched()
            elif case == 'repeat':
                focus('#view')
                page.keyboard.down('f')
                settle()
                pairs['repeat'][0] = action()
                page.keyboard.down('f')
                page.keyboard.up('f')
                settle()
                pairs['repeat'][1] = action()
        except Error as exc:
            errors.append(case + ': ' + str(exc)[:200])
        finally:
            ctx.close()
    core['clean'] = not errors
    return result


if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    base = """
    const q = x=>document.querySelector(x);
    function toggle(){return document.fullscreenElement?document.exitFullscreen():q('#panel').requestFullscreen()}
    q('#full').onclick=toggle;
    document.onfullscreenchange=()=>q('#full').textContent=document.fullscreenElement?'Exit fullscreen':'Fullscreen';
    q('#search').oninput=e=>document.querySelectorAll('li').forEach(li=>li.hidden=!li.innerText.toLowerCase().includes(e.target.value.toLowerCase()));
    """
    scoped = "q('#view').addEventListener('keydown',e=>{if(e.key==='f'&&!e.repeat&&!e.defaultPrevented)toggle()});"
    bad = "document.onkeydown=e=>{if(e.key==='f')toggle()};"
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        for task in TASKS:
            r = grade(b, task, '' if task == 'landing' else base+scoped)
            print(task, r, flush=True)
            assert all(r['core'].values()) and all(all(v) for v in r['pairs'].values())
        for js in [base,base+bad]:
            r = grade(b, 'viewer', js)
            print('mutant',r,flush=True)
            assert not all(r['pairs']['binding']) and not all(r['pairs']['repeat'])
        b.close()
