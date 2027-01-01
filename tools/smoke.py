"""Check built page responses on ephemeral loopback HTTP. Run after check.py public."""
from html.parser import HTMLParser
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1] / 'public'
TYPES = {
    '.txt': 'text/plain; charset=utf-8', '.xml': 'application/xml',
    '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8',
    '.js': 'text/javascript; charset=utf-8', '.webp': 'image/webp',
    '.svg': 'image/svg+xml', '.woff2': 'font/woff2',
}


class Pages(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path not in self.server.pages:
            self.send_error(404)
            return
        mime, data = self.server.pages[self.path]
        self.send_response(200)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ('href', 'src', 'srcset') or not value:
                continue
            for item in value.split(',') if key == 'srcset' else [value]:
                url = urlsplit(item.split()[0])
                if url.scheme or url.netloc or not url.path:
                    continue
                path = unquote(url.path).removeprefix('./').lstrip('/')
                self.paths.add('/' + path)


def main():
    # HTTP paths are exact keys in a fixed map, never input to a file open.
    pages = {}
    for file in ROOT.rglob('*'):
        if file.suffix in TYPES and file.is_file() and file.resolve().is_relative_to(ROOT):
            pages['/' + file.relative_to(ROOT).as_posix()] = (TYPES[file.suffix], file.read_bytes())
    pages['/'] = pages['/index.html']
    links = Links()
    links.paths.update(('/', '/editor.html', '/docs.html', '/privacy.html', '/roadmap.html', '/404.html'))
    for path in sorted(links.paths):
        links.feed(pages[path][1].decode())
    links.paths.update(('/robots.txt', '/sitemap.xml', '/llms.txt', '/llms-full.txt'))
    with HTTPServer(('127.0.0.1', 0), Pages) as server:
        server.pages = pages
        thread = Thread(target=server.serve_forever, args=(0.05,))
        thread.start()
        try:
            for path in sorted(links.paths):
                conn = HTTPConnection('127.0.0.1', server.server_port, timeout=5)
                try:
                    conn.request('GET', path)
                    response = conn.getresponse()
                    body = response.read()
                    if response.status != 200 or not body or response.getheader('Content-Length') != str(len(body)):
                        raise ValueError(f'Invalid HTTP response for {path}')
                    if (response.getheader('Content-Type'), body) != pages[path]:
                        raise ValueError(f'Invalid content type or body for {path}')
                finally:
                    conn.close()
        finally:
            server.shutdown()
            thread.join()
    print(f'HTTP smoke passed for {len(links.paths)} local resources')


if __name__ == '__main__':
    main()
