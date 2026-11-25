import json
import sqlite3
import unittest
from pathlib import Path

class PracticeTests(unittest.TestCase):
    def test_content_contract(self):
        with sqlite3.connect(Path(__file__).with_name('french_course.sqlite')) as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM practice_sets').fetchone()[0],145)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM practice_items').fetchone()[0],520)
            self.assertEqual({r[0] for r in db.execute('SELECT DISTINCT level_code FROM practice_sets')},{'A0','A1','A2','B1','B2','C1','C2'})
            for kind,payload in db.execute('SELECT kind,payload_json FROM practice_items'):
                task=json.loads(payload)
                self.assertTrue(task['explanation'])
                self.assertEqual(kind,task['kind'])
                if kind=='choice':
                    self.assertIn(task['answer'],task['options'])
                    self.assertEqual(len(task['options']),len(set(task['options'])))
                elif kind=='order':self.assertEqual(' '.join(task['tokens']),task['answer'])
                elif kind=='true_false':self.assertIsInstance(task['answer'],bool)
                elif kind=='match':self.assertEqual(len(task['answer']),len({r for _,r in task['answer']}))
            self.assertEqual(db.execute('PRAGMA foreign_key_check').fetchall(),[])
