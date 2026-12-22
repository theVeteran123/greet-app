

import unittest

from greet import greet_user


class TestGreet(unittest.TestCase):

    def test_greet_user(self):
        self.assertEqual(
            greet_user("Kristiyan"),
            "Hello Kristiyan, welcome to my application!"
        )

