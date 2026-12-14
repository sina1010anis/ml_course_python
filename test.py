import unittest
from cu_py import slick_string

class TestSlick(unittest.TestCase):
    def test_simpel(self):
        a = "Hello"
        res = 5
        self.assertEqual(len(slick_string(a)), res)
    def test_simpel_2(self):
        a = "oipsoiposdifposdifposdifposidfopsidofpispdifpsodifposdifposdifop"
        res = len(a)
        self.assertEqual(len(slick_string(a)), res)
        
if __name__ == "__main__":
    unittest.main()