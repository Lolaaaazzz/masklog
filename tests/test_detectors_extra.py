import unittest

from masklog.detectors import detect


class ExtraDetectorTest(unittest.TestCase):
    def labels(self, text):
        return [finding.label for finding in detect(text)]

    def test_slack_token(self):
        self.assertIn("SLACK_TOKEN", self.labels("xoxb-1234567890-abcdefghij"))

    def test_bearer_token(self):
        self.assertIn(
            "BEARER_TOKEN", self.labels("Authorization: Bearer abcdefghijklmnop")
        )

    def test_credential_assignment(self):
        self.assertIn("CREDENTIAL", self.labels('password = "hunter2secret"'))

    def test_private_key_wins_over_other_rules(self):
        text = (
            "-----BEGIN OPENSSH PRIVATE KEY-----\n"
            "AAAA\n"
            "-----END OPENSSH PRIVATE KEY-----"
        )
        self.assertEqual(self.labels(text), ["PRIVATE_KEY"])

    def test_domestic_number_is_not_flagged_as_phone(self):
        self.assertNotIn("PHONE", self.labels("order 1234567890 shipped"))

    def test_empty_text(self):
        self.assertEqual(detect(""), [])


if __name__ == "__main__":
    unittest.main()
