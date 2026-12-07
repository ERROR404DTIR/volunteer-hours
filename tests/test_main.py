import csv,io,unittest
from main import run
class Tests(unittest.TestCase):
 def test_sample(self):
  rows=list(csv.DictReader(io.StringIO("volunteer,date,start,end,break_min\nAri,2026-10-01,09:00,12:00,15\n")))
  result=run(rows)
  assert result['total_hours']==2.75
if __name__=="__main__": unittest.main()
