import tempfile
import unittest
from pathlib import Path
from evaluate import evaluate

class Metrics(unittest.TestCase):
    def test_fixture(self):
        a=evaluate('example_predictions.csv',['baseline','local'],'example_pairs.csv',100)
        self.assertEqual((a['proteins'],a['sites'],a['pairs'],a['groups']),(2,4,2,2))
        self.assertEqual(a['models']['baseline']['pair_accuracy'],.25)
        self.assertEqual(a['models']['local']['pair_accuracy'],1.)
        self.assertAlmostEqual(a['models']['local']['mae'],.075)
        self.assertAlmostEqual(a['models']['local']['rmse'],(.03/4)**.5)
        self.assertEqual(a,evaluate('example_predictions.csv',['baseline','local'],draws=100))
    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as root:
            p=Path(root)/'pairs.csv'
            p.write_text('protein,site_a,site_b\ndemo_1,1,20\ndemo_1,20,1\n')
            with self.assertRaisesRegex(ValueError,'duplicate'):
                evaluate('example_predictions.csv',['baseline','local'],p,100)

if __name__=='__main__':unittest.main()
