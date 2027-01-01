from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
import os
import sys


class LocalLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                self.references.append(value)


def export_static_site(site):
    required_pages = (
        "index.html",
        "Home/Urunler.html",
        "Home/Hakkimizda.html",
        "Home/Iletisim.html",
        "Home/Referanslar.html",
    )
    missing_pages = [page for page in required_pages if not (site / page).is_file()]
    if missing_pages:
        raise RuntimeError(f"Static export is missing pages: {', '.join(missing_pages)}")

    remaps = []
    for asset in site.rglob("*"):
        if not asset.is_file() or "?" not in asset.name:
            continue
        old_path = asset.relative_to(site)
        clean_name, query = old_path.as_posix().split("?", 1)
        suffix = Path(clean_name).suffix
        if suffix and query.endswith(suffix):
            query = query[: -len(suffix)]
        remaps.append((old_path, Path(clean_name), query, asset))

    pages = list(site.rglob("*.html"))
    for page in pages:
        contents = page.read_text(encoding="utf-8")
        for old_path, clean_path, query, _ in remaps:
            old_ref = quote(os.path.relpath(site / old_path, page.parent), safe="/=")
            new_ref = quote(os.path.relpath(site / clean_path, page.parent), safe="/=")
            contents = contents.replace(old_ref, f"{new_ref}?{query}")
        page.write_text(contents, encoding="utf-8")

    for _, clean_path, _, asset in remaps:
        target = site / clean_path
        target.parent.mkdir(parents=True, exist_ok=True)
        asset.rename(target)

    broken_links = []
    for page in pages:
        links = LocalLinks()
        links.feed(page.read_text(encoding="utf-8"))
        for reference in links.references:
            parsed = urlsplit(reference)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            target = (page.parent / unquote(parsed.path)).resolve()
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                broken_links.append(f"{page.relative_to(site)} -> {reference}")
    if broken_links:
        raise RuntimeError("Static export has broken local links:\n" + "\n".join(broken_links))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: export-static-site.py <site-directory>")
    export_static_site(Path(sys.argv[1]).resolve())
