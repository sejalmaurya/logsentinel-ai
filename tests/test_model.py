import unittest
from model import detect,load_data,FEATURES
class Tests(unittest.TestCase):
    def test_rank(self):
        result=detect(load_data())
        self.assertGreaterEqual(result.head(10).is_demo_anomaly.sum(),8)
        self.assertTrue(result.head(5).alert.all())
    def test_invalid(self):
        with self.assertRaises(ValueError): detect(load_data().drop(columns=FEATURES[0]))
    def test_negative(self):
        data=load_data()
        data.loc[0,FEATURES[0]]=-1
        with self.assertRaises(ValueError): detect(data)
    def test_threshold(self):
        self.assertGreaterEqual(detect(load_data(),alert_fraction=.3).alert.sum(),detect(load_data(),alert_fraction=.05).alert.sum())
