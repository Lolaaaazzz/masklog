import unittest

from masklog.detectors import detect


class DetectorsTest(unittest.TestCase):
    def labels(self, text):
        return [finding.label for finding in detect(text)]

    def test_email(self):
        self.assertIn("EMAIL", self.labels("contact alice@example.com now"))

    def test_aws_access_key(self):
        self.assertIn("AWS_ACCESS_KEY", self.labels("key AKIAIOSFODNN7EXAMPLE here"))

    def test_github_token(self):
        self.assertIn("GITHUB_TOKEN", self.labels("ghp_" + "a" * 36))

    def test_private_key_block(self):
        text = "-----BEGIN RSA PRIVATE KEY-----\nMIIE\n-----END RSA PRIVATE KEY-----"
        self.assertIn("PRIVATE_KEY", self.labels(text))

    def test_jwt(self):
        text = "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0In0.abcdefghij"
        self.assertIn("JWT", self.labels(text))

    def test_credit_card_passes_luhn(self):
        self.assertIn("CREDIT_CARD", self.labels("card 4111 1111 1111 1111 ok"))

    def test_credit_card_bad_checksum_is_ignored(self):
        self.assertNotIn("CREDIT_CARD", self.labels("card 4111 1111 1111 1112 ok"))

    def test_phone(self):
        self.assertIn("PHONE", self.labels("call +1 415 555 0100 today"))

    def test_findings_do_not_overlap(self):
        findings = detect("alice@example.com")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].start, 0)
        self.assertEqual(findings[0].end, len("alice@example.com"))

    def test_clean_text(self):
        self.assertEqual(detect("nothing sensitive here"), [])


if __name__ == "__main__":
    unittest.main()
