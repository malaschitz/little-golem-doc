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
        self.feed(path.read_text(encoding="utf-8"))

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
count = 0
for path in root.rglob("index.html"):
    relative = path.relative_to(root)
    if relative.parts[0] == "sk" or "_print" in relative.parts:
        continue
    english = Page(path)
    if english.redirect:  # Hugo alias redirect
        continue
    url = "/" + relative.as_posix().removesuffix("index.html")
    slovak = Page(root / "sk" / relative)
    assert english.lang == "en" and slovak.lang == "sk", url
    assert english.switches.get("sk") == "/sk" + url, url
    assert slovak.switches.get("en") == url, url
    for link in english.links | slovak.links:
        target = root / link.lstrip("/")
        if link.endswith("/"):
            target = target / "index.html"
        assert target.is_file(), (url, link)
    count += 1

assert count and (root / "sk/help/index.html").is_file()
for lang in ("en", "sk"):
    index, = root.glob(f"offline-search-index-{lang}.*.json")
    refs = {entry["ref"] for entry in json.loads(index.read_text(encoding="utf-8"))}
    assert ("/sk/help/" if lang == "sk" else "/help/") in refs
    assert all(ref.startswith("/sk/") == (lang == "sk") for ref in refs)
print(f"Verified {count} article pairs and both search indexes")
