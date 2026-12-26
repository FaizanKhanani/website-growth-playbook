#!/usr/bin/env python3
"""Website Growth Playbook: deterministic site checks.

Fetches one page plus robots.txt and the XML sitemap, then checks crawlability,
indexability, redirects, on-page tags, structured data, image basics, AI crawler
access and security headers. It reports only what it observed, with evidence,
so an AI agent (or a person) can build an audit on facts instead of guesses.

Zero dependencies: Python 3.9+ standard library only.

Usage:
    python3 site_check.py https://example.com/
    python3 site_check.py https://example.com/pricing/ --json
    python3 site_check.py https://example.com/ --output report.md

Exit code: 0 when no Critical findings, 1 when there is at least one, 2 on usage
or fetch errors.

Maintained by TekShove: https://github.com/FaizanKhanani/website-growth-playbook
License: MIT
"""

from __future__ import annotations

import argparse
import json
import re
import socket
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from dataclasses import asdict, dataclass, field
from html.parser import HTMLParser

__version__ = "1.3.0"

USER_AGENT = (
    "Mozilla/5.0 (compatible; WebsiteGrowthPlaybookAudit/%s; "
    "+https://github.com/FaizanKhanani/website-growth-playbook)" % __version__
)
TIMEOUT = 20
MAX_BYTES = 5_000_000
MAX_REDIRECTS = 10
REPO = "https://github.com/FaizanKhanani/website-growth-playbook/blob/main/"

GUIDES = {
    "technical": REPO + "seo/technical-seo-checklist.md",
    "onpage": REPO + "seo/on-page-seo-checklist.md",
    "schema": REPO + "schema/json-ld-templates.md",
    "ai": REPO + "seo/ai-search-aeo-geo.md#ai-crawlers-by-purpose",
    "cwv": REPO + "performance/core-web-vitals.md",
    "security": REPO + "security/security-headers.md",
    "a11y": REPO + "design/accessibility-checklist.md",
    "social": REPO + "templates/meta-tags.html",
    "launch": REPO + "launch/website-launch-checklist.md",
    "analytics": REPO + "analytics/analytics-and-consent.md",
}

# Bots grouped by purpose. Sources are listed in seo/ai-search-aeo-geo.md.
AI_SEARCH_BOTS = ["OAI-SearchBot", "Claude-SearchBot", "PerplexityBot"]
AI_TRAINING_BOTS = ["GPTBot", "ClaudeBot", "Google-Extended", "Applebot-Extended", "CCBot"]
SEARCH_ENGINE_BOTS = ["Googlebot", "Bingbot"]

# Patterns for credentials that must never reach the browser. Publishable keys
# (Stripe pk_, Google Maps AIza restricted by referrer) are fine and not listed.
SECRET_PATTERNS = [
    ("Stripe secret key", r"\b(sk|rk)_live_[0-9A-Za-z]{20,}"),
    ("OpenAI API key", r"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{32,}"),
    ("Anthropic API key", r"\bsk-ant-[A-Za-z0-9_-]{32,}"),
    ("AWS access key ID", r"\b(AKIA|ASIA)[0-9A-Z]{16}\b"),
    ("GitHub token", r"\b(ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{30,}"),
    ("Slack token", r"\bxox[abprs]-[0-9A-Za-z-]{10,}"),
    ("Private key block", r"-----BEGIN (?:RSA |EC |OPENSSH |)PRIVATE KEY-----"),
    ("Supabase service_role JWT", r"service_role"),
    ("SendGrid API key", r"\bSG\.[A-Za-z0-9_-]{22}\.[A-Za-z0-9_-]{43}"),
    ("Twilio auth token pattern", r"\bSK[0-9a-fA-F]{32}\b"),
]
ANALYTICS_MARKERS = {
    "Google Analytics / Tag Manager": ("googletagmanager.com", "gtag(", "google-analytics.com"),
    "Meta Pixel": ("connect.facebook.net", "fbq("),
    "Plausible": ("plausible.io",),
    "Matomo": ("matomo", "piwik"),
    "Microsoft Clarity": ("clarity.ms",),
    "HubSpot": ("js.hs-scripts.com", "hs-analytics"),
}
SPAM_MARKERS = ("recaptcha", "hcaptcha", "turnstile", "challenges.cloudflare.com", "honeypot",
                "akismet", "friendlycaptcha", "wpcf7", "cf-turnstile")

PRIORITY_ORDER = {"Critical": 0, "High": 1, "Medium": 2, "Info": 3}


# --------------------------------------------------------------------------
# Data model
# --------------------------------------------------------------------------
@dataclass
class Finding:
    id: str
    priority: str  # Critical, High, Medium, Info
    area: str
    status: str  # fail, warn, pass, info
    title: str
    evidence: str
    fix: str = ""
    guide: str = ""


@dataclass
class Response:
    url: str
    status: int
    headers: dict
    body: bytes
    chain: list = field(default_factory=list)  # list of (status, url)
    error: str = ""

    def header(self, name: str) -> str:
        return self.headers.get(name.lower(), "")

    @property
    def text(self) -> str:
        charset = "utf-8"
        m = re.search(r"charset=([\w-]+)", self.header("content-type"), re.I)
        if m:
            charset = m.group(1)
        try:
            return self.body.decode(charset, errors="replace")
        except LookupError:
            return self.body.decode("utf-8", errors="replace")


# --------------------------------------------------------------------------
# HTTP
# --------------------------------------------------------------------------
class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _open_once(url: str, method: str = "GET"):
    opener = urllib.request.build_opener(_NoRedirect)
    req = urllib.request.Request(url, method=method, headers={
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en",
    })
    try:
        resp = opener.open(req, timeout=TIMEOUT)
    except urllib.error.HTTPError as e:  # 3xx (redirects disabled), 4xx, 5xx
        resp = e
    headers = {k.lower(): v for k, v in resp.headers.items()}
    body = b""
    if method == "GET":
        try:
            body = resp.read(MAX_BYTES)
        except Exception:  # noqa: BLE001 - truncated bodies are still useful
            body = b""
    return resp.status if hasattr(resp, "status") else resp.code, headers, body


def fetch(url: str, follow: bool = True) -> Response:
    chain = []
    current = url
    for _ in range(MAX_REDIRECTS + 1):
        try:
            status, headers, body = _open_once(current)
        except (urllib.error.URLError, socket.timeout, ssl.SSLError, ConnectionError, OSError) as e:
            reason = getattr(e, "reason", e)
            return Response(current, 0, {}, b"", chain, error=str(reason))
        chain.append((status, current))
        location = headers.get("location")
        if follow and status in (301, 302, 303, 307, 308) and location:
            current = urllib.parse.urljoin(current, location)
            continue
        return Response(current, status, headers, body, chain)
    return Response(current, 0, {}, b"", chain, error="too many redirects")


# --------------------------------------------------------------------------
# HTML parsing
# --------------------------------------------------------------------------
class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self.html_lang = None
        self.metas = []  # list of attr dicts
        self.links = []  # list of attr dicts
        self.h1 = []
        self._in_h1 = False
        self._h1_buf = ""
        self.headings = []  # levels in document order
        self.imgs = []
        self.scripts = []  # attr dicts
        self.jsonld = []
        self._in_jsonld = False
        self._jsonld_buf = ""
        self.iframes = []
        self.anchors = 0
        self.forms = 0
        self.inputs = []
        self.inline_js = []
        self._in_script = False
        self._script_buf = ""

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v if v is not None else "") for k, v in attrs}
        if tag == "html":
            self.html_lang = a.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links.append(a)
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.headings.append(int(tag[1]))
            if tag == "h1":
                self._in_h1 = True
                self._h1_buf = ""
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "iframe":
            self.iframes.append(a)
        elif tag == "a" and a.get("href"):
            self.anchors += 1
        elif tag == "form":
            self.forms += 1
        elif tag in ("input", "textarea", "select"):
            self.inputs.append(a)
        elif tag == "script":
            self.scripts.append(a)
            if a.get("type", "").strip().lower() == "application/ld+json":
                self._in_jsonld = True
                self._jsonld_buf = ""
            elif not a.get("src"):
                self._in_script = True
                self._script_buf = ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "h1" and self._in_h1:
            self._in_h1 = False
            self.h1.append(" ".join(self._h1_buf.split()))
        elif tag == "script" and self._in_jsonld:
            self._in_jsonld = False
            self.jsonld.append(self._jsonld_buf)
        elif tag == "script" and self._in_script:
            self._in_script = False
            self.inline_js.append(self._script_buf)

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_h1:
            self._h1_buf += data
        if self._in_jsonld:
            self._jsonld_buf += data
        if self._in_script:
            self._script_buf += data

    # helpers
    def meta(self, name=None, prop=None):
        for m in self.metas:
            if name and m.get("name", "").lower() == name:
                return m.get("content", "")
            if prop and m.get("property", "").lower() == prop:
                return m.get("content", "")
        return None

    def link_rel(self, rel):
        out = []
        for link in self.links:
            rels = link.get("rel", "").lower().split()
            if rel in rels:
                out.append(link)
        return out


def jsonld_types(obj, out):
    if isinstance(obj, dict):
        t = obj.get("@type")
        if isinstance(t, str):
            out.append(t)
        elif isinstance(t, list):
            out.extend(str(x) for x in t)
        for v in obj.values():
            jsonld_types(v, out)
    elif isinstance(obj, list):
        for v in obj:
            jsonld_types(v, out)
    return out


# --------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------
class Auditor:
    def __init__(self, url: str):
        if not re.match(r"^https?://", url, re.I):
            url = "https://" + url
        self.input_url = url
        self.findings: list[Finding] = []
        self.facts: dict = {}

    def add(self, *args, **kwargs):
        self.findings.append(Finding(*args, **kwargs))

    # ---- run -------------------------------------------------------------
    def run(self):
        page = fetch(self.input_url)
        self.page = page
        if page.error or page.status == 0:
            self.add("fetch", "Critical", "Access", "fail", "Page could not be fetched",
                     f"{self.input_url}: {page.error or 'no response'}",
                     "Check DNS, the SSL certificate and that the server is up. If a firewall "
                     "blocks unknown bots, test from a browser instead.", GUIDES["technical"])
            return self
        self.final = urllib.parse.urlsplit(page.url)
        self.origin = f"{self.final.scheme}://{self.final.netloc}"
        self.facts.update({
            "input_url": self.input_url,
            "final_url": page.url,
            "status": page.status,
            "redirect_chain": [f"{s} {u}" for s, u in page.chain],
        })
        self.check_status_and_redirects()
        if page.status >= 400:
            if page.status in (401, 403, 405, 406, 429, 503) or page.header("cf-mitigated") or "cloudflare" in page.header("server").lower():
                self.add("bot-protection", "Info", "Access", "info",
                         "The server may be blocking automated requests",
                         f"HTTP {page.status}, server: {page.header('server') or 'unknown'}",
                         "Browsers and Googlebot may see a different result. Check the URL in a browser and in "
                         "Search Console URL Inspection, or allowlist this check. Other checks were skipped.",
                         GUIDES["technical"])
            return self
        self.check_https_and_host()
        html_ok = "html" in page.header("content-type").lower() or page.text.lstrip()[:15].lower().startswith(("<!doctype", "<html"))
        if html_ok:
            self.doc = PageParser()
            try:
                self.doc.feed(page.text)
            except Exception as e:  # noqa: BLE001
                self.add("html-parse", "Info", "On-page", "info", "HTML could not be fully parsed", str(e))
            self.check_indexability()
            self.check_onpage()
            self.check_structured_data()
            self.check_images_and_media()
            self.check_mixed_content()
            self.check_frontend_secrets()
            self.check_launch_basics()
        else:
            self.add("not-html", "High", "On-page", "warn", "Response is not an HTML page",
                     f"Content-Type: {page.header('content-type') or 'missing'}")
        self.check_robots_and_sitemap()
        self.check_security_headers()
        self.check_exposed_files()
        self.check_404()
        self.check_llms_txt()
        return self

    # ---- status & redirects ---------------------------------------------
    def check_status_and_redirects(self):
        p = self.page
        hops = len(p.chain) - 1
        if p.status >= 400:
            self.add("status", "Critical", "Access", "fail", f"Page returns HTTP {p.status}",
                     f"{p.url} -> {p.status}", "Make sure the URL returns 200, or redirect it to the right page.",
                     GUIDES["technical"])
        else:
            self.add("status", "Info", "Access", "pass", f"Page returns HTTP {p.status}", p.url)
        if hops >= 2:
            self.add("redirect-chain", "High", "Redirects", "fail", f"Redirect chain with {hops} hops",
                     " -> ".join(f"{s} {u}" for s, u in p.chain),
                     "Point the first URL straight at the final URL in one 301.", GUIDES["technical"])
        temp = [(s, u) for s, u in p.chain[:-1] if s in (302, 303, 307)]
        if temp:
            self.add("redirect-temporary", "Medium", "Redirects", "warn", "Temporary redirect used",
                     ", ".join(f"{s} {u}" for s, u in temp),
                     "Use 301 (or 308) for permanent moves so signals pass to the new URL.", GUIDES["technical"])

    def check_https_and_host(self):
        host = self.final.hostname or ""
        if self.final.scheme != "https":
            self.add("https", "Critical", "Security", "fail", "Final URL is not HTTPS", self.page.url,
                     "Install a certificate and 301 redirect all HTTP URLs to HTTPS.", GUIDES["security"])
            return
        # http -> https in one hop
        http_url = urllib.parse.urlunsplit(("http", self.final.netloc, self.final.path or "/", "", ""))
        r = fetch(http_url)
        if r.error:
            self.add("http-redirect", "Info", "Security", "info", "HTTP version not reachable", f"{http_url}: {r.error}")
        elif len(r.chain) > 1 and r.chain[1][1].startswith("https://") or (r.url.startswith("https://") and r.status < 400):
            hops = len(r.chain) - 1
            st = "pass" if hops == 1 else "warn"
            self.add("http-redirect", "Info" if hops == 1 else "High", "Security", st,
                     "HTTP redirects to HTTPS" + ("" if hops == 1 else f" in {hops} hops"),
                     " -> ".join(f"{s} {u}" for s, u in r.chain),
                     "" if hops == 1 else "Redirect HTTP straight to the final HTTPS URL in one hop.",
                     GUIDES["technical"])
        else:
            self.add("http-redirect", "Critical", "Security", "fail", "HTTP does not redirect to HTTPS",
                     " -> ".join(f"{s} {u}" for s, u in r.chain) or http_url,
                     "Add a site-wide 301 from http:// to https://. See templates/htaccess-redirects.txt.",
                     GUIDES["technical"])
        # www / non-www
        alt = host[4:] if host.startswith("www.") else "www." + host
        if host.count(".") >= 1 and not re.match(r"^[\d.]+$", host):
            alt_url = f"https://{alt}/"
            r2 = fetch(alt_url)
            if r2.error:
                self.add("host-variant", "Info", "Redirects", "info", f"{alt} does not resolve or has no valid certificate",
                         r2.error[:200])
            elif urllib.parse.urlsplit(r2.url).hostname == host:
                self.add("host-variant", "Info", "Redirects", "pass", f"{alt} redirects to {host}",
                         " -> ".join(f"{s} {u}" for s, u in r2.chain))
            elif r2.status < 400:
                self.add("host-variant", "High", "Redirects", "fail", f"Both {host} and {alt} serve pages",
                         f"{alt_url} -> {r2.status} {r2.url}",
                         "Pick one host and 301 redirect the other to it.", GUIDES["technical"])

    # ---- indexability ---------------------------------------------------
    def check_indexability(self):
        d = self.doc
        robots_meta = " ".join(filter(None, [d.meta(name="robots"), d.meta(name="googlebot")])).lower()
        x_robots = self.page.header("x-robots-tag").lower()
        if "noindex" in robots_meta or "noindex" in x_robots:
            src = "meta robots" if "noindex" in robots_meta else "X-Robots-Tag header"
            self.add("noindex", "Critical", "Indexing", "fail", "Page is set to noindex",
                     f"{src}: {robots_meta or x_robots}",
                     "Remove noindex if this page should appear in search (common WordPress launch mistake).",
                     GUIDES["technical"])
        else:
            self.add("noindex", "Info", "Indexing", "pass", "No noindex found", "meta robots and X-Robots-Tag checked")
        if "nosnippet" in robots_meta or "nosnippet" in x_robots:
            self.add("nosnippet", "Medium", "AI search", "warn", "nosnippet limits how Google can show this page, including in AI features",
                     robots_meta or x_robots, "Keep only if you intend to limit snippets.", GUIDES["ai"])
        canon = d.link_rel("canonical")
        if not canon:
            self.add("canonical", "Medium", "Indexing", "warn", "No canonical tag", self.page.url,
                     "Add a self-referencing <link rel=\"canonical\"> with an absolute URL.", GUIDES["technical"])
        else:
            if len(canon) > 1:
                self.add("canonical-multi", "High", "Indexing", "fail", f"{len(canon)} canonical tags found",
                         ", ".join(c.get("href", "") for c in canon), "Keep exactly one.", GUIDES["technical"])
            href = canon[0].get("href", "")
            absu = urllib.parse.urljoin(self.page.url, href)
            self.facts["canonical"] = absu
            if not href.lower().startswith("http"):
                self.add("canonical-relative", "Medium", "Indexing", "warn", "Canonical is a relative URL", href,
                         "Use an absolute https URL.", GUIDES["technical"])
            norm = lambda u: u.split("#")[0].rstrip("/").lower()  # noqa: E731
            if norm(absu) != norm(self.page.url):
                self.add("canonical-other", "High", "Indexing", "warn", "Canonical points to a different URL",
                         f"page: {self.page.url} | canonical: {absu}",
                         "Fine for duplicates. If this page should rank on its own, make the canonical self-referencing.",
                         GUIDES["technical"])
            else:
                self.add("canonical", "Info", "Indexing", "pass", "Self-referencing canonical", absu)

    # ---- on-page --------------------------------------------------------
    def check_onpage(self):
        d = self.doc
        title = " ".join(d.title.split())
        self.facts["title"] = title
        if not title:
            self.add("title", "High", "On-page", "fail", "Missing <title>", "", "Add a unique, descriptive title.", GUIDES["onpage"])
        elif len(title) > 65:
            self.add("title-length", "Medium", "On-page", "warn", f"Title is {len(title)} characters and may be cut off on mobile",
                     title, "About 50 to 60 characters is a practical guide, not a Google rule.", GUIDES["onpage"])
        else:
            self.add("title", "Info", "On-page", "pass", f"Title present ({len(title)} chars)", title)
        desc = d.meta(name="description")
        if desc is None or not desc.strip():
            self.add("meta-description", "High", "On-page", "fail", "Missing meta description", "",
                     "Write a unique summary of the page with a reason to click.", GUIDES["onpage"])
        else:
            self.facts["meta_description"] = desc.strip()
            self.add("meta-description", "Info", "On-page", "pass", f"Meta description present ({len(desc.strip())} chars)", desc.strip()[:200])
        if len(d.h1) == 0:
            self.add("h1", "High", "On-page", "fail", "No H1 heading", "", "Add one H1 that states the page topic.", GUIDES["onpage"])
        elif len(d.h1) > 1:
            self.add("h1", "Medium", "On-page", "warn", f"{len(d.h1)} H1 headings", " | ".join(d.h1)[:300],
                     "Use one clear H1; use H2 and below for sections.", GUIDES["onpage"])
        else:
            self.add("h1", "Info", "On-page", "pass", "One H1", d.h1[0][:200])
        skips = [f"H{a}->H{b}" for a, b in zip(d.headings, d.headings[1:]) if b > a + 1]
        if skips:
            self.add("heading-order", "Medium", "Accessibility", "warn", "Heading levels are skipped",
                     ", ".join(skips[:8]), "Don't jump levels (for example H2 to H4).", GUIDES["a11y"])
        if not d.html_lang:
            self.add("lang", "Medium", "Accessibility", "fail", "<html> has no lang attribute", "",
                     "Add lang, for example <html lang=\"en\">.", GUIDES["a11y"])
        vp = d.meta(name="viewport")
        if not vp:
            self.add("viewport", "High", "Mobile", "fail", "No viewport meta tag", "",
                     "Add <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">.", GUIDES["technical"])
        elif "user-scalable=no" in vp.replace(" ", "").lower() or re.search(r"maximum-scale=1(\.0)?\b", vp):
            self.add("viewport-zoom", "Medium", "Accessibility", "fail", "Viewport blocks zooming", vp,
                     "Remove user-scalable=no and maximum-scale=1.", GUIDES["a11y"])
        missing_og = [p for p in ("og:title", "og:description", "og:image") if not d.meta(prop=p)]
        if missing_og:
            self.add("open-graph", "Medium", "Social", "warn", "Open Graph tags missing", ", ".join(missing_og),
                     "Add Open Graph tags and a 1200 x 630 share image.", GUIDES["social"])
        else:
            og = d.meta(prop="og:image")
            if og and not og.lower().startswith("http"):
                self.add("og-image-relative", "Medium", "Social", "warn", "og:image is not an absolute URL", og,
                         "Use a full https URL.", GUIDES["social"])

    # ---- structured data -----------------------------------------------
    def check_structured_data(self):
        d = self.doc
        types, errors = [], []
        for i, raw in enumerate(d.jsonld, 1):
            try:
                jsonld_types(json.loads(raw), types)
            except json.JSONDecodeError as e:
                errors.append(f"block {i}: {e.msg} at line {e.lineno} col {e.colno}")
        self.facts["jsonld_types"] = sorted(set(types))
        if errors:
            self.add("jsonld-invalid", "High", "Structured data", "fail", "Invalid JSON-LD (Google ignores broken blocks)",
                     "; ".join(errors), "Fix the JSON syntax and re-test in the Rich Results Test.", GUIDES["schema"])
        if not d.jsonld:
            self.add("jsonld", "Medium", "Structured data", "warn", "No JSON-LD structured data", "",
                     "Add Organization or LocalBusiness on the homepage, plus page-specific types.", GUIDES["schema"])
        else:
            self.add("jsonld", "Info", "Structured data", "pass", f"{len(d.jsonld)} JSON-LD block(s)",
                     ", ".join(sorted(set(types))) or "no @type found")
        deprecated = sorted({t for t in types if t in ("FAQPage", "HowTo")})
        if deprecated:
            self.add("jsonld-deprecated", "Info", "Structured data", "info",
                     "FAQPage / HowTo markup no longer produces Google rich results",
                     ", ".join(deprecated),
                     "Valid markup and harmless. Don't expect a visual result in Google from it.", GUIDES["schema"])
        counts = {t: types.count(t) for t in ("Organization", "WebSite", "LocalBusiness")}
        dup = [f"{t} x{n}" for t, n in counts.items() if n > 1]
        if dup:
            self.add("jsonld-duplicate", "Medium", "Structured data", "warn", "Same entity type declared more than once",
                     ", ".join(dup), "Often a theme plus an SEO plugin both output schema. Keep one source.", GUIDES["schema"])

    # ---- images & media -------------------------------------------------
    def check_images_and_media(self):
        imgs = self.doc.imgs
        if not imgs:
            return
        no_alt = [i.get("src", "")[:80] for i in imgs if "alt" not in i]
        no_dims = [i.get("src", "")[:80] for i in imgs if not (i.get("width") and i.get("height"))]
        if no_alt:
            self.add("img-alt", "Medium", "Accessibility", "fail", f"{len(no_alt)} of {len(imgs)} images have no alt attribute",
                     ", ".join(no_alt[:5]), "Add descriptive alt text, or alt=\"\" for decorative images.", GUIDES["a11y"])
        if no_dims:
            self.add("img-dimensions", "High", "Performance", "warn", f"{len(no_dims)} of {len(imgs)} images lack width and height",
                     ", ".join(no_dims[:5]), "Set width and height (or CSS aspect-ratio) to prevent layout shift (CLS).",
                     GUIDES["cwv"])
        first = imgs[0]
        if first.get("loading", "").lower() == "lazy":
            self.add("lcp-lazy", "High", "Performance", "warn", "First image in the HTML is lazy loaded",
                     first.get("src", "")[:120],
                     "If this is the hero / LCP image, remove loading=\"lazy\" and add fetchpriority=\"high\".", GUIDES["cwv"])
        no_title_iframes = [f.get("src", "")[:80] for f in self.doc.iframes if not f.get("title")]
        if no_title_iframes:
            self.add("iframe-title", "Medium", "Accessibility", "warn", f"{len(no_title_iframes)} iframe(s) without a title",
                     ", ".join(no_title_iframes[:3]), "Add a short title attribute describing each embed.", GUIDES["a11y"])
        ext = [s.get("src") for s in self.doc.scripts if s.get("src", "").startswith(("http", "//"))
               and urllib.parse.urlsplit(urllib.parse.urljoin(self.page.url, s.get("src"))).hostname != self.final.hostname]
        hosts = sorted({urllib.parse.urlsplit(urllib.parse.urljoin(self.page.url, u)).hostname for u in ext})
        self.facts["third_party_script_hosts"] = hosts
        if len(hosts) >= 8:
            self.add("third-party", "High", "Performance", "warn", f"{len(hosts)} third-party script hosts",
                     ", ".join(hosts[:12]), "Remove unused tags and delay chat, heatmap and pixel scripts. Main cause of poor INP.",
                     GUIDES["cwv"])
        elif hosts:
            self.add("third-party", "Info", "Performance", "info", f"{len(hosts)} third-party script host(s)", ", ".join(hosts))

    def check_mixed_content(self):
        if self.final.scheme != "https":
            return
        refs = []
        for i in self.doc.imgs:
            refs.append(i.get("src", ""))
        for s in self.doc.scripts:
            refs.append(s.get("src", ""))
        for link in self.doc.links:
            if "stylesheet" in link.get("rel", "").lower():
                refs.append(link.get("href", ""))
        for f in self.doc.iframes:
            refs.append(f.get("src", ""))
        mixed = [r for r in refs if r.lower().startswith("http://")]
        if mixed:
            self.add("mixed-content", "High", "Security", "fail", f"{len(mixed)} insecure (http://) resource(s) on an HTTPS page",
                     ", ".join(mixed[:5]), "Load every resource over https.", GUIDES["security"])

    # ---- robots.txt & sitemap ------------------------------------------
    def check_robots_and_sitemap(self):
        robots_url = self.origin + "/robots.txt"
        r = fetch(robots_url)
        sitemaps = []
        if r.error or r.status >= 500:
            self.add("robots", "High", "Crawling", "fail", "robots.txt unreachable or server error",
                     f"{robots_url}: {r.error or r.status}",
                     "A 5xx on robots.txt can make Google pause crawling. Serve 200 (or 404 if you have none).",
                     GUIDES["technical"])
        elif r.status == 404:
            self.add("robots", "Medium", "Crawling", "warn", "No robots.txt (404)", robots_url,
                     "Optional, but useful to declare your sitemap. See templates/robots.txt.", GUIDES["technical"])
        elif r.status == 200:
            body = r.text
            rp = urllib.robotparser.RobotFileParser()
            rp.parse(body.splitlines())
            page = self.page.url
            for bot in SEARCH_ENGINE_BOTS:
                if not rp.can_fetch(bot, page):
                    self.add(f"robots-{bot.lower()}", "Critical", "Crawling", "fail", f"robots.txt blocks {bot} from this page",
                             f"{robots_url} disallows {page} for {bot}",
                             "Remove the Disallow rule if this page should be in search.", GUIDES["technical"])
            blocked_search = [b for b in AI_SEARCH_BOTS if not rp.can_fetch(b, page)]
            blocked_train = [b for b in AI_TRAINING_BOTS if not rp.can_fetch(b, page)]
            self.facts["ai_search_bots_blocked"] = blocked_search
            self.facts["ai_training_bots_blocked"] = blocked_train
            if blocked_search:
                self.add("ai-search-bots", "High", "AI search", "warn", "AI search crawlers are blocked",
                         ", ".join(blocked_search),
                         "Blocking these can keep the site out of ChatGPT search, Claude and Perplexity answers. "
                         "Allow them unless that is intended.", GUIDES["ai"])
            else:
                self.add("ai-search-bots", "Info", "AI search", "pass", "AI search crawlers allowed", ", ".join(AI_SEARCH_BOTS))
            self.add("ai-training-bots", "Info", "AI search", "info",
                     "AI training crawlers: " + ("blocked: " + ", ".join(blocked_train) if blocked_train else "none blocked"),
                     "A deliberate business choice. It does not affect AI search citations.", guide=GUIDES["ai"])
            # CSS/JS blocked?
            for path in ("/wp-content/", "/wp-includes/", "/assets/", "/static/", "/_next/static/"):
                if f"Disallow: {path}" in body and not rp.can_fetch("Googlebot", self.origin + path + "x.css"):
                    self.add("robots-assets", "High", "Crawling", "fail", f"robots.txt may block render resources ({path})",
                             f"Disallow: {path}", "Never block CSS, JS or images that pages need to render.", GUIDES["technical"])
            sitemaps = [ln.split(":", 1)[1].strip() for ln in body.splitlines() if ln.lower().startswith("sitemap:")]
            if not sitemaps:
                self.add("robots-sitemap", "Medium", "Crawling", "warn", "robots.txt does not declare a sitemap", robots_url,
                         "Add: Sitemap: https://yourdomain/sitemap.xml", GUIDES["technical"])
        sm_url = sitemaps[0] if sitemaps else self.origin + "/sitemap.xml"
        s = fetch(sm_url)
        if s.error or s.status != 200:
            alt = self.origin + "/sitemap_index.xml"
            s2 = fetch(alt) if not sitemaps else s
            if not sitemaps and s2.status == 200 and not s2.error:
                s, sm_url = s2, alt
            else:
                self.add("sitemap", "High", "Indexing", "fail", "XML sitemap not found",
                         f"{sm_url}: {s.error or s.status}",
                         "Generate an XML sitemap, declare it in robots.txt and submit it in Search Console and Bing.",
                         GUIDES["technical"])
                return
        text = s.text
        locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", text)
        is_index = "<sitemapindex" in text
        self.facts["sitemap"] = {"url": sm_url, "is_index": is_index, "loc_count": len(locs)}
        if not locs:
            self.add("sitemap", "High", "Indexing", "fail", "Sitemap has no <loc> entries", sm_url,
                     "Check the generator; the sitemap should list canonical, indexable URLs.", GUIDES["technical"])
        else:
            kind = "sitemap index" if is_index else "sitemap"
            self.add("sitemap", "Info", "Indexing", "pass", f"{kind} found with {len(locs)} entries", sm_url)
            if len(locs) > 50000:
                self.add("sitemap-size", "High", "Indexing", "fail", "Sitemap exceeds 50,000 URLs", str(len(locs)),
                         "Split it and use a sitemap index.", GUIDES["technical"])
            insecure = [u for u in locs if u.startswith("http://")] if self.final.scheme == "https" else []
            if insecure:
                self.add("sitemap-http", "Medium", "Indexing", "warn", f"{len(insecure)} sitemap URLs use http://",
                         ", ".join(insecure[:3]), "List only the final https canonical URLs.", GUIDES["technical"])

    # ---- secrets in front-end code ------------------------------------
    def check_frontend_secrets(self):
        sources = [("page HTML", self.page.text)]
        same_origin = []
        for sc in self.doc.scripts:
            src = sc.get("src")
            if not src:
                continue
            full = urllib.parse.urljoin(self.page.url, src)
            if urllib.parse.urlsplit(full).hostname == self.final.hostname:
                same_origin.append(full)
        for js in same_origin[:15]:
            r = fetch(js)
            if r.status == 200 and not r.error:
                sources.append((js, r.text))
        hits = []
        for where, text in sources:
            for label, pat in SECRET_PATTERNS:
                m = re.search(pat, text)
                if m:
                    if label.startswith("Supabase") and "supabase" not in text.lower():
                        continue
                    val = m.group(0)
                    masked = val[:8] + "..." if len(val) > 12 else val
                    hits.append(f"{label} in {where[-80:]} ({masked})")
        self.facts["scripts_scanned_for_secrets"] = len(sources)
        if hits:
            self.add("frontend-secrets", "Critical", "Security", "fail", "Secret credentials are exposed in front-end code",
                     "; ".join(hits[:5]),
                     "Revoke and rotate these keys NOW, then move the calls to a server route. Anything sent to the browser is public.",
                     GUIDES["launch"])
        else:
            self.add("frontend-secrets", "Info", "Security", "pass", "No secret key patterns found in HTML or same-origin JS",
                     f"{len(sources)} source(s) scanned")

    def check_exposed_files(self):
        probes = [
            ("/.env", lambda t: bool(re.search(r"^[A-Z0-9_]{3,}=", t, re.M))),
            ("/.git/config", lambda t: "[core]" in t),
            ("/wp-config.php.bak", lambda t: "DB_PASSWORD" in t),
            ("/.DS_Store", lambda t: "Bud1" in t),
        ]
        exposed = []
        for path, looks_real in probes:
            r = fetch(self.origin + path, follow=False)
            if r.status == 200 and not r.error and looks_real(r.text[:20000]):
                exposed.append(self.origin + path)
        if exposed:
            self.add("exposed-files", "Critical", "Security", "fail", "Private files are publicly downloadable",
                     ", ".join(exposed),
                     "Block them at the server, delete them from the web root and rotate any passwords or keys inside.",
                     GUIDES["security"])
        else:
            self.add("exposed-files", "Info", "Security", "pass", "No exposed .env, .git or backup config files", "4 paths probed")

    def check_404(self):
        probe = self.origin + "/wgp-check-this-page-does-not-exist-404/"
        r = fetch(probe)
        if r.error:
            return
        if r.status == 200:
            self.add("soft-404", "High", "Indexing", "fail", "Missing pages return 200 instead of 404 (soft 404)",
                     f"{probe} -> {' -> '.join(f'{s} {u}' for s, u in r.chain)}",
                     "Return a real 404 status with a helpful custom page (search, top links, contact).", GUIDES["technical"])
        elif r.status in (404, 410):
            body = r.text.lower()
            helpful = len(re.findall(r"<a\s", body)) >= 3
            if helpful:
                self.add("custom-404", "Info", "UX", "pass", f"Missing pages return {r.status} with a custom page", probe)
            else:
                self.add("custom-404", "Medium", "UX", "warn", f"404 status is correct, but the 404 page looks bare",
                         f"{probe} -> {r.status}", "Add navigation, search and links to key pages so visitors don't leave.",
                         GUIDES["launch"])
        elif len(r.chain) > 1:
            self.add("soft-404", "Medium", "Indexing", "warn", "Missing pages redirect instead of returning 404",
                     " -> ".join(f"{s} {u}" for s, u in r.chain),
                     "Redirecting every missing page (often to the homepage) is treated as a soft 404. Return 404.",
                     GUIDES["technical"])

    def check_launch_basics(self):
        d = self.doc
        html = self.page.text.lower()
        icons = d.link_rel("icon") + d.link_rel("shortcut")
        if not icons:
            r = fetch(self.origin + "/favicon.ico")
            if r.status != 200 or r.error:
                self.add("favicon", "Medium", "Brand", "warn", "No favicon found", "no <link rel=icon> and /favicon.ico not 200",
                         "Add a favicon; Google shows it next to your result. See templates/meta-tags.html.", GUIDES["launch"])
            else:
                self.add("favicon", "Info", "Brand", "pass", "Favicon found", "/favicon.ico")
        else:
            self.add("favicon", "Info", "Brand", "pass", "Favicon declared", icons[0].get("href", ""))
        found = [name for name, marks in ANALYTICS_MARKERS.items() if any(m in html for m in marks)]
        self.facts["analytics"] = found
        if found:
            self.add("analytics", "Info", "Tracking", "pass", "Analytics detected", ", ".join(found))
        else:
            self.add("analytics", "High", "Tracking", "warn", "No analytics tag detected in the HTML",
                     "Checked for GA4/GTM, Meta Pixel, Plausible, Matomo, Clarity, HubSpot",
                     "Install analytics and conversion tracking before launch (it may load via a consent tool; verify in the browser).",
                     GUIDES["analytics"])
        if d.forms:
            spam = [m for m in SPAM_MARKERS if m in html]
            if not spam:
                self.add("form-spam", "Medium", "Forms", "warn", f"{d.forms} form(s) with no visible spam protection",
                         "No reCAPTCHA, hCaptcha, Turnstile, Akismet or honeypot marker found",
                         "Add a honeypot field or Turnstile/reCAPTCHA, plus server-side validation and rate limiting.",
                         GUIDES["launch"])
            else:
                self.add("form-spam", "Info", "Forms", "pass", "Form spam protection detected", ", ".join(spam))
            unlabeled = [i for i in d.inputs if i.get("type", "text") not in ("hidden", "submit", "button")
                         and not (i.get("id") or i.get("aria-label") or i.get("aria-labelledby"))]
            if unlabeled:
                self.add("form-labels", "Medium", "Accessibility", "warn", f"{len(unlabeled)} form field(s) cannot be tied to a label",
                         ", ".join(i.get("name", "?") for i in unlabeled[:5]),
                         "Give each field an id with a matching <label for>, or an aria-label.", GUIDES["a11y"])
            required = sum(1 for i in d.inputs if "required" in i)
            self.facts["form_fields_required"] = required

    def check_llms_txt(self):
        r = fetch(self.origin + "/llms.txt", follow=False)
        ok = r.status == 200 and not r.error and r.text.lstrip().startswith("#")
        self.facts["llms_txt"] = ok
        self.add("llms-txt", "Info", "AI search", "info",
                 "llms.txt " + ("found" if ok else "not found"),
                 "Optional. Google says it is not needed for its AI features; some other AI tools may read it. "
                 "Template: templates/llms.txt", guide=GUIDES["ai"])

    # ---- security headers ----------------------------------------------
    def check_security_headers(self):
        h = self.page.headers
        if self.final.scheme == "https":
            hsts = h.get("strict-transport-security", "")
            if not hsts:
                self.add("hsts", "Medium", "Security", "warn", "No Strict-Transport-Security header", "",
                         "Roll out HSTS in stages, starting with max-age=300.", GUIDES["security"])
            else:
                m = re.search(r"max-age=(\d+)", hsts)
                self.add("hsts", "Info", "Security", "pass", "HSTS present", hsts)
                if m and int(m.group(1)) < 86400:
                    self.add("hsts-short", "Info", "Security", "info", "HSTS max-age is short (fine during rollout)", hsts)
        wanted = {
            "x-content-type-options": "X-Content-Type-Options",
            "referrer-policy": "Referrer-Policy",
            "content-security-policy": "Content-Security-Policy",
            "permissions-policy": "Permissions-Policy",
        }
        missing = [v for k, v in wanted.items() if k not in h]
        csp = h.get("content-security-policy", "")
        if "x-frame-options" not in h and "frame-ancestors" not in csp:
            missing.append("X-Frame-Options or CSP frame-ancestors")
        if missing:
            self.add("security-headers", "Medium", "Security", "warn", f"{len(missing)} recommended security header(s) missing",
                     ", ".join(missing), "Copy the block for your server from security/security-headers.md.", GUIDES["security"])
        else:
            self.add("security-headers", "Info", "Security", "pass", "Recommended security headers present", "")
        server = h.get("server", "") + " " + h.get("x-powered-by", "")
        if re.search(r"\d+\.\d+", server):
            self.add("server-version", "Medium", "Security", "warn", "Server software version is exposed", server.strip(),
                     "Hide version numbers (ServerTokens Prod / server_tokens off / remove X-Powered-By).", GUIDES["security"])


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------
ICON = {"Critical": "🔴 Critical", "High": "🟠 High", "Medium": "🟡 Medium", "Info": "ℹ️ Info"}


def to_markdown(a: Auditor) -> str:
    out = ["# Site check report", ""]
    f = a.facts
    out += [f"- **URL checked:** {a.input_url}",
            f"- **Final URL:** {f.get('final_url', 'n/a')} (HTTP {f.get('status', 'n/a')})",
            f"- **Tool:** site_check.py v{__version__}, Website Growth Playbook", ""]
    problems = sorted([x for x in a.findings if x.status in ("fail", "warn")], key=lambda x: PRIORITY_ORDER[x.priority])
    passes = [x for x in a.findings if x.status == "pass"]
    infos = [x for x in a.findings if x.status == "info"]
    counts = {p: sum(1 for x in problems if x.priority == p) for p in ("Critical", "High", "Medium")}
    out += [f"**Summary:** {counts['Critical']} critical, {counts['High']} high, {counts['Medium']} medium issues. "
            f"{len(passes)} checks passed.", ""]
    if problems:
        out += ["## Issues", "", "| Priority | Area | Issue | Evidence | Fix | Guide |", "|---|---|---|---|---|---|"]
        for x in problems:
            ev = x.evidence.replace("|", "\\|").replace("\n", " ")[:220]
            fix = x.fix.replace("|", "\\|")
            guide = f"[guide]({x.guide})" if x.guide else ""
            out.append(f"| {ICON[x.priority]} | {x.area} | {x.title} | {ev} | {fix} | {guide} |")
        out.append("")
    if passes:
        out += ["## Passed", ""] + [f"- ✅ {x.title}" + (f": `{x.evidence[:120]}`" if x.evidence else "") for x in passes] + [""]
    if infos:
        out += ["## Notes", ""] + [f"- {x.title}" + (f": {x.evidence[:160]}" if x.evidence else "") for x in infos] + [""]
    out += ["## Not checked by this script", "",
            "Core Web Vitals field data (use PageSpeed Insights or Search Console), rendered JavaScript content, "
            "contrast and keyboard access, Google Business Profile, backlinks and content quality. "
            "Check these manually with the linked guides.", ""]
    return "\n".join(out)


def main(argv=None) -> int:
    # Windows consoles and pipes often default to cp1252, which can't print every character
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Deterministic website checks from the Website Growth Playbook.")
    ap.add_argument("url", help="Page URL to check, e.g. https://example.com/")
    ap.add_argument("--json", action="store_true", help="Print JSON instead of Markdown")
    ap.add_argument("--output", "-o", help="Write the report to this file")
    ap.add_argument("--version", action="version", version=__version__)
    args = ap.parse_args(argv)
    a = Auditor(args.url).run()
    if args.json:
        report = json.dumps({"version": __version__, "facts": a.facts,
                             "findings": [asdict(x) for x in a.findings]}, indent=2, ensure_ascii=False)
    else:
        report = to_markdown(a)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(report + "\n")
        print(f"Report written to {args.output}")
    else:
        print(report)
    if any(x.id == "fetch" for x in a.findings):
        return 2
    return 1 if any(x.priority == "Critical" and x.status == "fail" for x in a.findings) else 0


if __name__ == "__main__":
    sys.exit(main())
