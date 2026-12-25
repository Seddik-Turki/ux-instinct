import sys,unittest,shlex
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'package'))
import route

cases=[
 ('Build a warehouse dashboard with a drill-down by carrier','linkscope','stable keys'),
 ('Build a linked chart and a table of sales by quarter','linkscope','stable keys'),
 ('Create a fleet dashboard with sensor readings','observations','missing as zero'),
 ('Show missing samples in the telemetry chart','observations','provenance'),
 ('Create a plot with prediction intervals','forecast','interval meaning'),
 ('Make an actual vs. forecast dashboard','forecast','interval meaning'),
 ('Build a month-over-month comparison of site traffic','panelcompare','timestamp'),
 ('Build side-by-side charts for three locations','panelcompare','timestamp'),
 ('Create a weekly performance summary with charts','insight','zero baseline'),
 ('Add generated insights to our marketing dashboard','insight','speculation'),
 ('Build a financial table for a tablet','cellcontext','row, column'),
 ('Make a responsive table with grouped headers','cellcontext','stacking'),
 ('Build a sortable sales table','table','aria-sort'),
 ('Build a warehouse dashboard with filters','navigation','history'),
 ('Build a dashboard for editing form submissions','edits','revision'),
 ('Make an orders table with bulk actions','bulk','Shift+Space'),
]
skips=[
 ('Build a dashboard without a forecast chart','forecast'),
 ('Build a read-only sales dashboard','edits'),
 ('Create an inventory dashboard','navigation'),
 ('Build a reservation page to book a table','cellcontext'),
 ('Add a chart without error bars','forecast'),
 ('Build a dashboard without linked views','linkscope'),
 ('Build a static page about small multiples','panelcompare'),
 ('Create a data grid for editing rows','cellcontext'),
 ('Write a Python class for missing values','observations'),
 ('Explain prediction intervals','forecast'),
 ('Change only the color of a data table','cellcontext'),
 ('Create a backend-only API for analytics insights','insight'),
]
class Analytics(unittest.TestCase):
 def test_scenarios(self):
  for q,topic,phrase in cases:
   with self.subTest(q=q):
    ids,body=route.select(q)
    self.assertIn(topic,ids)
    self.assertIn(phrase,body)
    self.assertLessEqual(len(body),1450)
    self.assertLessEqual(len(ids),4)
    msg=route.deferred(q)
    self.assertNotIn(phrase,msg)
    self.assertIn(topic,shlex.split(msg.split(chr(96))[1])[3:])
 def test_skips(self):
  for q,topic in skips:
   with self.subTest(q=q):
    self.assertNotIn(topic,route.select(q)[0])
 def test_scope(self):
  ids,body=route.select("Build a dashboard with filters, a forecast chart, linked views and a time series")
  self.assertTrue({'forecast','linkscope','observations'}.issubset(ids))
  self.assertLessEqual(len(body),1450)
