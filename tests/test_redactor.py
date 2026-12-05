import unittest

from masklog.detectors import detect
from masklog.redactor import redact


class RedactorTest(unittest.TestCase):
    def test_placeholder_style(self):
        text = "mail alice@example.com now"
        self.assertEqual(redact(text, detect(text)), "mail [REDACTED:EMAIL] now")

    def test_stars_style(self):
        text = "alice@example.com"
        self.assertEqual(redact(text, detect(text), style="stars"), "*" * len(text))

    def test_unknown_style_raises(self):
        with self.assertRaises(ValueError):
            redact("x", [], style="nope")


if __name__ == "__main__":
    unittest.main()
