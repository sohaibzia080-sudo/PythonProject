# test_string_utils.py

import unittest
from string_utils import reverse_string

class TestReverseString(unittest.TestCase):

    #Normal Cases
    def test_reverse_normal_string(self):
        self.assertEqual(reverse_string("hello"), "olleh")

    def test_reverse_with_spaces(self):
        self.assertEqual(reverse_string("hello world"), "dlrow olleh")

    #Edge Cases
    def test_empty_string(self):
        self.assertEqual(reverse_string(""), "")

    def test_single_character(self):
        self.assertEqual(reverse_string("a"), "a")

    #Error Cases
    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            reverse_string(123)

    def test_none_input(self):
        with self.assertRaises(TypeError):
            reverse_string(None)


if __name__ == "__main__":
    unittest.main()