import contextlib
import io
import json
import os
import tempfile
import unittest

from masklog.cli import main


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = os.path.join(self.tmp.name, "app.log")
        with open(self.path, "w", encoding="utf-8") as handle:
            handle.write("login alice@example.com from 203.0.113.42\n")

    def run_cli(self, argv):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(io.StringIO()):
            code = main(argv)
        return code, buffer.getvalue()

    def test_scan_reports_findings(self):
        code, output = self.run_cli(["scan", self.path])
        self.assertEqual(code, 0)
        self.assertIn("EMAIL", output)
        self.assertIn("IPV4", output)

    def test_scan_json(self):
        code, output = self.run_cli(["scan", self.path, "--json"])
        self.assertEqual(code, 0)
        payload = json.loads(output)
        self.assertEqual(payload["total"], 2)
        self.assertIn(self.path, payload["files"])

    def test_fail_on_find(self):
        code, _ = self.run_cli(["scan", self.path, "--fail-on-find", "--quiet"])
        self.assertEqual(code, 1)

    def test_fail_on_find_clean_file(self):
        clean = os.path.join(self.tmp.name, "clean.log")
        with open(clean, "w", encoding="utf-8") as handle:
            handle.write("all good\n")
        code, _ = self.run_cli(["scan", clean, "--fail-on-find"])
        self.assertEqual(code, 0)

    def test_scan_directory_skips_noise(self):
        noise = os.path.join(self.tmp.name, ".git")
        os.makedirs(noise)
        with open(os.path.join(noise, "config"), "w", encoding="utf-8") as handle:
            handle.write("email = hidden@example.com\n")
        code, output = self.run_cli(["scan", self.tmp.name, "--json"])
        self.assertEqual(code, 0)
        payload = json.loads(output)
        # Only app.log (email + IP) should be reported; .git/config is skipped.
        self.assertEqual(payload["total"], 2)

    def test_only_filter(self):
        code, output = self.run_cli(["scan", self.path, "--json", "--only", "EMAIL"])
        self.assertEqual(code, 0)
        payload = json.loads(output)
        self.assertEqual(payload["total"], 1)
        labels = [item["label"] for item in payload["files"][self.path]]
        self.assertEqual(labels, ["EMAIL"])

    def test_exclude_filter(self):
        code, output = self.run_cli(["scan", self.path, "--json", "--exclude", "IPV4"])
        self.assertEqual(code, 0)
        payload = json.loads(output)
        self.assertEqual(payload["total"], 1)
        labels = [item["label"] for item in payload["files"][self.path]]
        self.assertEqual(labels, ["EMAIL"])

    def test_labels_command(self):
        code, output = self.run_cli(["labels"])
        self.assertEqual(code, 0)
        labels = output.split()
        self.assertIn("EMAIL", labels)
        self.assertIn("AWS_ACCESS_KEY", labels)

    def test_stats_summary(self):
        buffer = io.StringIO()
        errors = io.StringIO()
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(errors):
            code = main(["scan", self.path, "--stats"])
        self.assertEqual(code, 0)
        summary = errors.getvalue()
        self.assertIn("summary:", summary)
        self.assertIn("EMAIL=1", summary)
        self.assertIn("IPV4=1", summary)

    def test_redact_writes_safe_copy(self):
        destination = os.path.join(self.tmp.name, "safe.log")
        code, _ = self.run_cli(["redact", self.path, "-o", destination])
        self.assertEqual(code, 0)
        with open(destination, encoding="utf-8") as handle:
            content = handle.read()
        self.assertIn("[REDACTED:EMAIL]", content)
        self.assertNotIn("alice@example.com", content)


if __name__ == "__main__":
    unittest.main()
