"""Run after a clean Hugo build: python3 scripts/check_languages.py public."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = set()
        self.switches = {}
        self.lang = None
        self.redirect = False
        content = path.read_text(encoding="utf-8")
        assert "[i18n] " not in content, f"Missing template translation in {path}"
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("http-equiv") == "refresh":
            self.redirect = True
        if tag == "html":
            self.lang = attrs.get("lang")
        if tag == "a" and "hreflang" in attrs:
            self.switches[attrs["hreflang"]] = attrs.get("href")
        for key in ("href", "src", "data-offline-search-index-json-src"):
            link = attrs.get(key) or ""
            if link.startswith("/") and not link.startswith("//"):
                self.links.add(unquote(urlsplit(link).path))


root = Path(sys.argv[1])
languages = ("en", "de", "fr", "es", "pt", "ru", "zh-hans", "zh-hant", "ja", "ko", "it", "pl", "nl", "tr", "uk", "hu", "cs", "sk")
count = 0
for path in root.rglob("index.html"):
    relative = path.relative_to(root)
    if relative.parts[0] in languages[1:] or "_print" in relative.parts:
        continue
    english = Page(path)
    if english.redirect:  # Hugo alias redirect
        continue
    url = "/" + relative.as_posix().removesuffix("index.html")
    pages = {lang: Page(root / lang / relative) for lang in languages[1:]}
    pages["en"] = english
    for lang, page in pages.items():
        assert page.lang == lang, url
        assert list(page.switches) == [code for code in languages if code != lang], (lang, url)
        for other in languages:
            if other != lang:
                prefix = "" if other == "en" else "/" + other
                assert page.switches.get(other) == prefix + url, (lang, other, url)
    for link in set.union(*(page.links for page in pages.values())):
        target = root / link.lstrip("/")
        if link.endswith("/"):
            target = target / "index.html"
        assert target.is_file(), (url, link)
    count += 1

assert count
for lang in languages:
    index, = root.glob(f"offline-search-index-{lang}.*.json")
    refs = {entry["ref"] for entry in json.loads(index.read_text(encoding="utf-8"))}
    prefix = "" if lang == "en" else "/" + lang
    assert prefix + "/help/" in refs
    for other in languages[1:]:
        assert all(ref.startswith(f"/{other}/") == (lang == other) for ref in refs)
print(f"Verified {count} articles and search in {languages}")
