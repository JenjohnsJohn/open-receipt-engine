import unittest
import app


class TestCases(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(app.receipt([]) == "TOTAL  0")

    def test_case_2(self):
        self.assertTrue(app.receipt([("Tea",2,150)]).endswith("TOTAL  300"))

    def test_case_3(self):
        self.assertTrue(app.receipt([("A",1,0)]) == app.receipt([("A",1,0)]))

    def test_rejection(self):
        with self.assertRaises(ValueError):
            app.receipt([("A",0,10)])
