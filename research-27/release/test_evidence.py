import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'package'))
import route


class ResearchChecks(unittest.TestCase):
    def test_contexts(self):
        for task, topics, check in [
            ('Build a shared whiteboard with a group chat', {'chat','historyscope'}, 'Preserve B'),
            ('Make a signup form with a gender field', {'identity','validation'}, 'skipped'),
            ('Build a product page with specifications', {'productdetail'}, 'variant'),
            ('Make a mobile reader', {'reading'}, 'anchor'),
            ('Build a 3D editor with a transform gizmo', {'media','manipulation'}, 'must not orbit'),
            ('Make an application form with a review step', {'wizard','validation'}, 'review'),
            ('Create a chat with unread counts and notification settings', {'chat','readstate','notifications'}, 'Background arrival'),
            ('Create a cookie banner', {'consent'}, 'refusal'),
            ('Add bulk actions to the orders table', {'bulk'}, 'Shift+Space'),
        ]:
            with self.subTest(task=task):
                ids, body = route.select(task)
                self.assertTrue(topics.issubset(ids), ids)
                self.assertIn(check, body)
                self.assertLessEqual(len(body), 1450)
                self.assertLessEqual(len(ids), 4)
                self.assertNotIn(check,route.deferred(task))

    def test_boundaries(self):
        for task, topic in [
            ('Build a chat without read receipts', 'readstate'),
            ('Build a signup form without a gender field', 'identity'),
            ('Build a checkout without a cookie banner', 'consent'),
            ('Design a 3D viewer without orbit controls', 'manipulation'),
            ('Build an article archive without a mobile reader', 'reading'),
            ('Create a chat without a shared whiteboard', 'historyscope'),
            ('Write documentation for the product page', 'productdetail'),
            ('Change only the color of the cookie banner', 'consent'),
            ('Build a profile page', 'identity'),
        ]:
            self.assertNotIn(topic,route.select(task)[0],task)

    def test_provenance(self):
        text=(ROOT/'ux-instinct/references/evidence.md').read_text(encoding='utf8')
        self.assertEqual(text.count('](https://doi.org/'),14)
        self.assertEqual(text.count('](https://github.com/'),8)
        self.assertNotIn('@',text)
        self.assertEqual(len(json.loads((ROOT/'requests.json').read_text(encoding='utf8'))),79)
