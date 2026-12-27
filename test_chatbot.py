'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''

import itertools
import unittest

from chatbot import run_dfa, run_pda, run_regex

CASES = {"mare": True, "marmare": True, "marmarmare": True, "": False,
         "e": False, "m": False, "mre": False, "amre": False,
         "mar": False, "maree": False, "marme": False, "maremar": False}


class ChatbotTests(unittest.TestCase):
    def test_cases(self):
        for word, expected in CASES.items():
            for machine in (run_dfa, run_regex, run_pda):
                with self.subTest(word=word, machine=machine.__name__):
                    self.assertEqual(machine(word), expected)

    def test_all_strings_up_to_length_8(self):
        for n in range(9):
            for letters in itertools.product("mare", repeat=n):
                word = "".join(letters)
                self.assertEqual(run_dfa(word), run_regex(word), word)
                self.assertEqual(run_dfa(word), run_pda(word), word)


if __name__ == "__main__":
    unittest.main()
