#!/usr/bin/env python3
import pathlib
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import weft_url_guard as guard


class UrlGuardTests(unittest.TestCase):
    def test_blocks_literal_ellipsis_placeholder(self):
        draft = (
            "https://weft.sh/...?utm_source=x&utm_medium=social"
            "&utm_campaign=reply-cost&utm_content=reply-YYYY-MM-DD-"
        )
        problems = guard.validate_text(draft, check_network=False)
        self.assertEqual(len(problems), 1)
        self.assertIn("literal ellipsis", problems[0])

    def test_blocks_reply_date_placeholder(self):
        draft = "https://weft.sh/pricing?utm_content=reply-YYYY-MM-DD-<slug>-NN"
        problems = guard.validate_text(draft, check_network=False)
        self.assertEqual(len(problems), 1)
        self.assertIn("YYYY-MM-DD", problems[0])

    def test_blocks_angle_and_brace_placeholders(self):
        self.assertTrue(guard.validate_text("https://weft.sh/<path>", check_network=False))
        self.assertTrue(guard.validate_text("https://weft.sh/{slug}", check_network=False))

    def test_allows_real_weft_url_when_200(self):
        class Resp:
            status = 200
            def geturl(self): return "https://weft.sh/move-from-vercel"
            def getcode(self): return 200
            def __enter__(self): return self
            def __exit__(self, *a): return False

        with mock.patch("urllib.request.urlopen", return_value=Resp()):
            self.assertEqual(
                guard.validate_text(
                    "Move off Vercel: https://weft.sh/move-from-vercel?utm_source=x&utm_content=2027-01-02-test-01",
                    check_network=True,
                ),
                [],
            )

    def test_blocks_weft_404(self):
        err = guard.urllib.error.HTTPError(
            "https://weft.sh/nope", 404, "Not Found", {}, None
        )
        with mock.patch("urllib.request.urlopen", side_effect=err):
            problems = guard.validate_text("https://weft.sh/nope", check_network=True)
        self.assertEqual(len(problems), 1)
        self.assertIn("HTTP 404", problems[0])

    def test_no_urls_in_plain_reply_ok(self):
        self.assertEqual(guard.validate_text("Usually redirects, then env vars.", check_network=True), [])


if __name__ == "__main__":
    unittest.main()
