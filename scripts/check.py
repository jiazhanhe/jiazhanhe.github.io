"""Check the publish directory without contacting external sites."""
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit

BASE = 'https://jiazhanhe.github.io/'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.canonical = None
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical = attrs.get('href')
        for name in ('src', 'href'):
            if name in attrs:
                self.links.append(attrs[name])


def check(root):
    if not (root / 'index.html').is_file():
        raise SystemExit('Missing index.html')
    pages = {}
    for path in root.rglob('*'):
        rel = path.relative_to(root)
        if path.is_symlink() or any(p.startswith('.') or p == 'drafts' for p in rel.parts):
            raise SystemExit(f'Unexpected file in published site: {rel}')
        if path.suffix != '.html':
            continue
        text = path.read_text(encoding='utf-8')
        if not text.strip() or any(s in text for s in ('Design preview · Sample content',
                                                         'noindex,nofollow', 'Nothing published yet.')):
            raise SystemExit(f'Preview or empty page: {rel}')
        page = pages[path] = Page(path)
        if not page.canonical or not page.canonical.startswith(BASE):
            raise SystemExit(f'Unexpected canonical URL on {rel}: {page.canonical}')
    if pages[root / 'index.html'].canonical != BASE:
        raise SystemExit('Homepage does not target the requested Pages root')
    for path, page in pages.items():
        for href in page.links:
            url = urlsplit(urljoin(page.canonical, href))
            if url.scheme != 'https' or url.netloc != urlsplit(BASE).netloc:
                continue
            dest = (root / unquote(url.path).lstrip('/')).resolve()
            if dest.is_dir():
                dest /= 'index.html'
            if root not in dest.parents or not dest.is_file():
                raise SystemExit(f'Broken link in {path.name}: {href}')
            if url.fragment and dest in pages and unquote(url.fragment) not in pages[dest].ids:
                raise SystemExit(f'Missing anchor in {path.name}: {href}')
    print(f'Checked {len(pages)} HTML page(s) and local links for {BASE}')


if __name__ == '__main__':
    check(Path(sys.argv[1] if len(sys.argv) > 1 else 'public').resolve())
