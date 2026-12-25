import json, unittest, tempfile, subprocess, sys, shlex
from pathlib import Path
from pair import compose, route
from install import setup

class DesignPass(unittest.TestCase):
    def test_delivery(self):
        prompts = list(json.loads(Path(__file__).with_name('requests.json').read_text(encoding='utf8')).values())
        prompts += ['Create a cart with quantity changes and bulk removal of selected items',
                    'Build a chat workspace with a modal and older messages',
                    'Build a 3D viewer for videos with a search field']
        for task in prompts:
            ids, checks = route.select(task)
            instruction = route.hook(task)['hookSpecificOutput']['additionalContext']
            command = shlex.split(instruction.split(chr(96))[1])
            self.assertEqual(command[:3], ['python', '.codex/ux-instinct/route.py', 'checks'])
            self.assertLess(len(instruction), 600)
            self.assertNotIn(checks, instruction)
            self.assertEqual(ids, [a for a in command[3:] if not a.startswith('--')])
            self.assertEqual((ids,checks),route.render(ids,'--scene' in command,detail=command[3:]))
            for card in route.library():
                self.assertNotIn(card['text'], instruction)

    def test_installed_lookup(self):
        with tempfile.TemporaryDirectory(prefix='design pass ') as d:
            setup(d)
            for task in ['Build a messaging app', 'Build a 3D viewer', 'Build a dashboard with bulk updates and undo']:
                msg = route.deferred(task + ' for SAMPLE_UNTRUSTED')
                self.assertNotIn('SAMPLE_UNTRUSTED',msg)
                args = shlex.split(msg.split(chr(96))[1])
                text = subprocess.check_output([sys.executable,*args[1:]],cwd=d,encoding='utf8')
                self.assertEqual(text.strip(), route.select(task)[1])
            setup(d, True)

    def test_chat_scope(self):
        for suffix,files,replies in [('',False,False),(' with attachments',True,False),(' with threaded replies',False,True),(' with attachments and replies',True,True)]:
            task='Build a simple team chat'+suffix
            ctx=route.deferred(task)
            checks=route.select(task)[1]
            self.assertEqual('--files' in ctx,files)
            self.assertEqual('--thread' in ctx,replies)
            self.assertEqual('picker' in checks,files)
            self.assertEqual('reply ID' in checks,replies)

    def test_pair(self):
        with tempfile.TemporaryDirectory() as d:
            host = Path(d)/'SKILL.md'
            host.write_text('Make a cart with undo and a modal.',encoding='utf8')
            task = 'Build a team chat'
            ids, checks, full = compose(task,[host])
            self.assertEqual(ids,['chat'])
            self.assertNotIn(checks, full)
            self.assertLess(full.index(host.read_text()),full.index(task))
            self.assertTrue(full.endswith(route.deferred(task,str(route.HERE/'route.py'))))
            self.assertNotIn('UX Instinct',compose('Change only the color of the chat', [host])[2])

if __name__=='__main__':unittest.main()

