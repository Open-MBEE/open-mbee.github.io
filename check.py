#!/usr/bin/env python3
"""Run offline website checks without rebuilding the working tree."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())

class PageCheck(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.stack, self.links, self.ids = path, [], [], set()
        self.h1 = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag not in VOID:
            self.stack.append(tag)
        self.h1 += tag == 'h1'
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                raise ValueError(f'{self.path}: duplicate id {attrs["id"]}')
            self.ids.add(attrs['id'])
        if tag == 'a' and attrs.get('href', '').startswith(('https://', 'http://', '//')):
            if attrs.get('target') != '_blank' or 'noopener' not in attrs.get('rel', '').split():
                raise ValueError(f'{self.path}: external link must open safely in a new tab: {attrs["href"]}')
        for key in ('href', 'src'):
            if attrs.get(key):
                self.links.append(attrs[key])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            raise ValueError(f'{self.path}: mismatched closing {tag}')


def main():
    subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests'], cwd=ROOT, check=True)
    with tempfile.TemporaryDirectory(prefix='openmbee-check-') as tmp:
        copy = Path(tmp)
        # The generator only reads root Python sources and emits root HTML.
        for path in ROOT.glob('*.py'):
            shutil.copy2(path, copy / path.name)
        subprocess.run([sys.executable, 'build.py'], cwd=copy, check=True, stdout=subprocess.DEVNULL)
        generated = {p.name: p.read_bytes() for p in copy.glob('*.html')}
        stale = [name for name, data in generated.items() if not (ROOT / name).exists() or (ROOT / name).read_bytes() != data]
        if stale:
            raise ValueError('Stale output; run python3 build.py: ' + ', '.join(stale))
        subprocess.run([sys.executable, 'build.py'], cwd=copy, check=True, stdout=subprocess.DEVNULL)
        if generated != {p.name: p.read_bytes() for p in copy.glob('*.html')}:
            raise ValueError('Build is not reproducible')
    pages = {}
    for name in generated:
        parser = PageCheck(name)
        parser.feed((ROOT / name).read_text())
        if parser.stack or parser.h1 != 1:
            raise ValueError(f'{name}: unclosed tags or incorrect H1 count')
        pages[name] = parser
    for name, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (ROOT / unquote(url.path.lstrip('/'))) if url.path else ROOT / name
            if not target.exists():
                raise ValueError(f'{name}: missing local target {link}')
            relative = str(target.relative_to(ROOT))
            if url.fragment and relative in pages and unquote(url.fragment) not in pages[relative].ids:
                raise ValueError(f'{name}: missing anchor {link}')
    print(f'PASS: helper tests, reproducible output, HTML structure and local links ({len(pages)} generated pages)')

if __name__ == '__main__':
    main()
