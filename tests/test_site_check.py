"""Tests for skills/website-audit/scripts/site_check.py.

Builds a deliberately broken demo site in a temp folder, serves it locally and
asserts that every planted problem is reported. Fake secrets are assembled at
runtime so no key-shaped string is ever committed to the repository.

Run:  python3 -m unittest discover -s tests -v
"""
import functools
import sys
import http.server
import importlib.util
import os
import socketserver
import tempfile
import threading
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "skills", "website-audit", "scripts", "site_check.py")
spec = importlib.util.spec_from_file_location("site_check", SCRIPT)
site_check = importlib.util.module_from_spec(spec)

sys.modules["site_check"] = site_check
spec.loader.exec_module(site_check)

BROKEN_HTML = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Demo Plumbing Co | Emergency Plumber in Springfield, open 24 hours a day every day</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="/">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[]}</script>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Demo",}</script>
<script src="/app.js"></script>
</head>
<body>
<h1>Emergency plumber</h1><h1>Call now</h1>
<h2>Services</h2><h4>Leaks</h4>
<form><input name="email" required><button>Send</button></form>
<img src="/hero.jpg" loading="lazy">
<iframe src="https://www.youtube-nocookie.com/embed/x"></iframe>
</body>
</html>"""

GOOD_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Demo Plumbing Co | Springfield</title>
<meta name="description" content="24/7 emergency plumbing in Springfield.">
<link rel="canonical" href="{origin}/">
<link rel="icon" href="/favicon.ico">
<meta property="og:title" content="Demo"><meta property="og:description" content="Demo">
<meta property="og:image" content="{origin}/share.jpg">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-TEST"></script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Demo"}}</script>
</head>
<body>
<h1>Emergency plumber</h1><h2>Services</h2>
<form><label for="e">Email</label><input id="e" name="email"><input name="hp_website" type="hidden" class="honeypot"></form>
<img src="/hero.jpg" alt="Van" width="1200" height="600" fetchpriority="high">
</body>
</html>"""


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def _serve(folder):
    handler = functools.partial(_QuietHandler, directory=folder)
    srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}"


class BrokenSiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        d = cls.tmp.name
        fake_stripe = "sk_" + "live_" + "51H" + "a" * 24
        fake_openai = "sk-" + "proj-" + "b" * 40
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(BROKEN_HTML)
        with open(os.path.join(d, "app.js"), "w") as f:
            f.write(f'const k = "{fake_stripe}"; const o = "{fake_openai}";')
        with open(os.path.join(d, ".env"), "w") as f:
            f.write("DB_PASSWORD=" + "x" * 8 + "\n")
        with open(os.path.join(d, "robots.txt"), "w") as f:
            f.write("User-agent: *\nDisallow: /wp-content/\n\nUser-agent: OAI-SearchBot\nDisallow: /\n")
        with open(os.path.join(d, "sitemap.xml"), "w") as f:
            f.write('<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                    "<url><loc>http://127.0.0.1/</loc></url></urlset>")
        cls.srv, cls.origin = _serve(d)
        cls.audit = site_check.Auditor(cls.origin + "/").run()
        cls.bad = {f.id for f in cls.audit.findings if f.status in ("fail", "warn")}

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()
        cls.tmp.cleanup()

    def test_critical_findings(self):
        for fid in ("https", "noindex", "frontend-secrets", "exposed-files"):
            self.assertIn(fid, self.bad, fid)

    def test_onpage_findings(self):
        for fid in ("meta-description", "viewport", "h1", "heading-order", "lang", "open-graph",
                    "canonical-relative", "title-length"):
            self.assertIn(fid, self.bad, fid)

    def test_structured_data(self):
        self.assertIn("jsonld-invalid", self.bad)
        infos = {f.id for f in self.audit.findings}
        self.assertIn("jsonld-deprecated", infos)

    def test_media_and_forms(self):
        for fid in ("img-alt", "img-dimensions", "lcp-lazy", "iframe-title", "form-spam", "form-labels", "favicon", "analytics"):
            self.assertIn(fid, self.bad, fid)

    def test_crawling(self):
        for fid in ("ai-search-bots", "robots-assets", "robots-sitemap", "custom-404"):
            self.assertIn(fid, self.bad, fid)

    def test_secret_is_masked(self):
        f = next(x for x in self.audit.findings if x.id == "frontend-secrets")
        self.assertNotIn("a" * 24, f.evidence)

    def test_markdown_and_exit(self):
        md = site_check.to_markdown(self.audit)
        self.assertIn("## Issues", md)
        self.assertIn("🔴 Critical", md)


class GoodSiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        d = cls.tmp.name
        cls.srv, cls.origin = _serve(d)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(GOOD_HTML.format(origin=cls.origin))
        with open(os.path.join(d, "robots.txt"), "w") as f:
            f.write(f"User-agent: *\nDisallow: /cart/\n\nSitemap: {cls.origin}/sitemap.xml\n")
        with open(os.path.join(d, "sitemap.xml"), "w") as f:
            f.write(f'<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                    f"<url><loc>{cls.origin}/</loc></url></urlset>")
        with open(os.path.join(d, "favicon.ico"), "wb") as f:
            f.write(b"\x00\x00\x01\x00")
        cls.audit = site_check.Auditor(cls.origin + "/").run()
        cls.bad = {f.id for f in cls.audit.findings if f.status in ("fail", "warn")}

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()
        cls.tmp.cleanup()

    def test_no_false_positives_on_clean_page(self):
        clean = {"noindex", "meta-description", "viewport", "h1", "lang", "open-graph", "jsonld-invalid",
                 "img-alt", "img-dimensions", "lcp-lazy", "frontend-secrets", "exposed-files", "analytics",
                 "favicon", "form-spam", "form-labels", "ai-search-bots", "robots-sitemap", "sitemap", "canonical-other"}
        self.assertEqual(set(), clean & self.bad, clean & self.bad)


if __name__ == "__main__":
    unittest.main()


# ---------------------------------------------------------------------------
# gsc_compare.py
# ---------------------------------------------------------------------------
GSC = os.path.join(HERE, "..", "skills", "search-console-tracking", "scripts", "gsc_compare.py")
_spec = importlib.util.spec_from_file_location("gsc_compare", GSC)
gsc_compare = importlib.util.module_from_spec(_spec)
sys.modules["gsc_compare"] = gsc_compare
_spec.loader.exec_module(gsc_compare)


class GscCompareTest(unittest.TestCase):
    def _write(self, d, name, text):
        p = os.path.join(d, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def test_two_exports(self):
        with tempfile.TemporaryDirectory() as d:
            b = self._write(d, "b.csv", "Top pages,Clicks,Impressions,CTR,Position\n"
                            "https://x.com/a,10,1000,1%,8.2\nhttps://x.com/b,50,2000,2.5%,3.1\n")
            a = self._write(d, "a.csv", "Top pages,Clicks,Impressions,CTR,Position\n"
                            "https://x.com/a,40,1500,2.67%,5.0\nhttps://x.com/b,30,1900,1.58%,4.0\n")
            key, before = gsc_compare.load_single(b)
            _, after = gsc_compare.load_single(a)
            rows = gsc_compare.compare(before, after)
            md = gsc_compare.report(rows, key)
            self.assertIn("| Clicks | 60 | 70 | +17% |", md)
            self.assertIn("https://x.com/a | 10 | 40 | +30", md)

    def test_compare_export(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._write(d, "c.csv",
                            "Top queries,Last 28 days Clicks,Previous 28 days Clicks,Last 28 days Impressions,"
                            "Previous 28 days Impressions,Last 28 days CTR,Previous 28 days CTR,"
                            "Last 28 days Position,Previous 28 days Position\n"
                            "plumber near me,1,200,500,300,0.2%,1%,12,6\n")
            key, before, after, labels = gsc_compare.load_compare(p)
            self.assertEqual(before["plumber near me"]["clicks"], 200)
            self.assertEqual(after["plumber near me"]["clicks"], 1)
            self.assertEqual(labels[1], "Last 28 days")


class BlockedSiteTest(unittest.TestCase):
    """A firewall answering 403 must not produce a pile of misleading findings."""

    def test_stops_early_with_bot_protection_note(self):
        class Forbidden(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(403)
                self.send_header("Server", "cloudflare")
                self.end_headers()
                self.wfile.write(b"blocked")

            def log_message(self, *args):
                pass

        srv = socketserver.TCPServer(("127.0.0.1", 0), Forbidden)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            audit = site_check.Auditor(f"http://127.0.0.1:{srv.server_address[1]}/").run()
        finally:
            srv.shutdown()
            srv.server_close()
        ids = {f.id for f in audit.findings}
        self.assertIn("bot-protection", ids)
        self.assertNotIn("sitemap", ids)
        self.assertNotIn("https", ids)


class ActionRunnerTest(unittest.TestCase):
    """The GitHub Action runner fails at the chosen priority and sets outputs."""

    def test_fail_on_levels(self):
        import subprocess
        runner = os.path.join(HERE, "..", "scripts", "action_runner.py")
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "index.html"), "w") as f:
                f.write(BROKEN_HTML)
            srv, origin = _serve(d)
            try:
                base = dict(os.environ, INPUT_URLS=origin + "/", SCRIPT=SCRIPT, RUNNER_TEMP=d,
                            GITHUB_OUTPUT=os.path.join(d, "out"), GITHUB_STEP_SUMMARY=os.path.join(d, "sum"))
                fail = subprocess.run([sys.executable, runner], env=dict(base, INPUT_FAIL_ON="critical"),
                                      capture_output=True, text=True)
                ok = subprocess.run([sys.executable, runner], env=dict(base, INPUT_FAIL_ON="none"),
                                    capture_output=True, text=True)
                bad = subprocess.run([sys.executable, runner], env=dict(base, INPUT_FAIL_ON="sometimes"),
                                     capture_output=True, text=True)
            finally:
                srv.shutdown()
                srv.server_close()
            self.assertEqual(fail.returncode, 1)
            self.assertEqual(ok.returncode, 0)
            self.assertEqual(bad.returncode, 2)
            outputs = open(os.path.join(d, "out")).read()
            self.assertRegex(outputs, r"critical=[1-9]")
            self.assertIn("# Website Growth Check", open(os.path.join(d, "sum")).read())
