import string
import unittest

from src.password_generator import generate_password


class GeneratePasswordTests(unittest.TestCase):
    def test_password_has_requested_length(self) -> None:
        password = generate_password(12, string.ascii_letters)

        self.assertEqual(len(password), 12)

    def test_password_uses_only_requested_characters(self) -> None:
        password = generate_password(20, "ab")

        self.assertTrue(set(password).issubset({"a", "b"}))


if __name__ == "__main__":
    unittest.main()
