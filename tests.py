import unittest
from soundex import letters_to_numbers, truncate_to_three_digits, add_zero_padding
from french_count import french_count, prepare_input
from english_count import english_count

class TestSequenceFunctions(unittest.TestCase):
    def setUp(self):
        self.f1 = letters_to_numbers()
        self.f2 = truncate_to_three_digits()
        self.f3 = add_zero_padding()

        self.french = french_count()
        self.english = english_count()

    def test_letters(self):
        self.assertEqual("".join(self.f1.transduce(x for x in "washington")), "w25235")
        self.assertEqual("".join(self.f1.transduce(x for x in "jefferson")), "j1625")
        self.assertEqual("".join(self.f1.transduce(x for x in "adams")), "a352")
        self.assertEqual("".join(self.f1.transduce(x for x in "bush")), "b2")

    def test_truncation(self):
        self.assertEqual("".join(self.f2.transduce(x for x in "a33333")), "a333")
        self.assertEqual("".join(self.f2.transduce(x for x in "123456")), "123")
        self.assertEqual("".join(self.f2.transduce(x for x in "11")), "11")
        self.assertEqual("".join(self.f2.transduce(x for x in "5")), "5")

    def test_padding(self):
        self.assertEqual("".join(self.f3.transduce(x for x in "3")), "300")
        self.assertEqual("".join(self.f3.transduce(x for x in "b56")), "b560")
        self.assertEqual("".join(self.f3.transduce(x for x in "c111")), "c111")

    def test_english_numbers(self):
        self.assertEqual(" ".join(self.english.transduce(prepare_input(1))),
                         "one")
        self.assertEqual(" ".join(self.english.transduce(prepare_input(100))),
                         "one hundred")
        self.assertEqual(" ".join(self.english.transduce(prepare_input(31))),
                         "thirty one")
        self.assertEqual(" ".join(self.english.transduce(prepare_input(99))),
                         "ninety nine")
        self.assertEqual(" ".join(self.english.transduce(prepare_input(300))),
                         "three hundred")
        assert(" ".join(self.english.transduce(prepare_input(555))) in
                    ["five hundred fifty five", "five hundred and fifty five"])
        assert(" ".join(self.english.transduce(prepare_input(131))) in
                         ["one hundred thirty one", "one hundred and thirty one"])
        self.assertEqual(" ".join(self.english.transduce(prepare_input(19))),
                         "nineteen")

    def test_french_numbers(self):
        self.assertEqual(" ".join(self.french.transduce(prepare_input(1))),
                         "un")
        self.assertEqual(" ".join(self.french.transduce(prepare_input(100))),
                         "cent")
        self.assertEqual(" ".join(self.french.transduce(prepare_input(31))),
                         "trente et un")
        self.assertEqual(" ".join(self.french.transduce(prepare_input(99))),
                         "quatre vingt dix neuf")
        self.assertEqual(" ".join(self.french.transduce(prepare_input(300))),
                         "trois cent")
        self.assertEqual(" ".join(self.french.transduce(prepare_input(555))),
                         "cinq cent cinquante cinq")
        self.assertEqual(" ".join(self.french.transduce(prepare_input(101))),
                         "cent un")
        self.assertEqual(" ".join(self.french.transduce(prepare_input(19))),
                         "dix neuf")


if __name__ == '__main__':
    unittest.main()
