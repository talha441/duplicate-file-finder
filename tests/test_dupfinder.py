import unittest,sys,os,tempfile,pathlib
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from dupfinder import find_duplicates
class T(unittest.TestCase):
 def test_dupes(self):
  with tempfile.TemporaryDirectory() as d:
   pathlib.Path(d,'a.txt').write_text('same');pathlib.Path(d,'b.txt').write_text('same');pathlib.Path(d,'c.txt').write_text('diff')
   self.assertEqual(find_duplicates(d)['duplicate_groups'],1)
if __name__=='__main__':unittest.main()
