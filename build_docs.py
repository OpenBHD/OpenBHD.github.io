"""Build the manual with a small, escaped Markdown dialect. No raw HTML."""
from html import escape
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public"
INLINE = re.compile(r"`([^`]+)`|\*\*([^*]+)\*\*|\[([^\]]+)\]\(([^)]+)\)")


def inline(text):
    parts = []
    end = 0
    for match in INLINE.finditer(text):
        parts.append(escape(text[end:match.start()]))
        code, bold, label, url = match.groups()
        if code:
            parts.append(f"<code>{escape(code)}</code>")
        elif bold:
            parts.append(f"<strong>{escape(bold)}</strong>")
        else:
            if not re.fullmatch(r"https://[^\s]+|(?:(?:roadmap|editor|docs|privacy)\.html)?#[a-z0-9-]+|mailto:openbhd@fastmail\.com", url):
                raise ValueError(f"Invalid manual link {url!r}")
            parts.append(f'<a href="{escape(url)}">{escape(label)}</a>')
        end = match.end()
    return "".join(parts) + escape(text[end:])


def illustration(line):
    match = re.fullmatch(r'!\[([^\]]+)\]\((manual/[a-z0-9-]+\.webp) "([^"]+)"\)', line)
    if not match or not (PUBLIC / match[2]).is_file():
        raise ValueError(f"Invalid illustration {line!r}")
    alt, path, caption = match.groups()
    with (PUBLIC / path).open("rb") as file:
        header = file.read(30)
    if header[12:16] != b"VP8 " or header[23:26] != b"\x9d\x01\x2a":
        raise ValueError(f"Expected a lossy WebP screenshot: {path}")
    width = int.from_bytes(header[26:28], "little") & 0x3fff
    height = int.from_bytes(header[28:30], "little") & 0x3fff
    return (f'<figure><a href="{path}"><img width="{width}" height="{height}" loading="lazy" decoding="async" src="{path}" alt="{escape(alt)}"></a>'
            f'<figcaption>{escape(caption)}</figcaption></figure>')


def render(source):
    sections = {}
    blocks = []
    lines = iter(source.splitlines())
    for line in lines:
        if not line.strip():
            continue
        if line.startswith("```"):
            code = []
            for raw in lines:
                if raw == "```":
                    break
                code.append(raw)
            else:
                raise ValueError("Unclosed code block")
            blocks.append("<pre><code>" + escape("\n".join(code)) + "</code></pre>")
        elif line.startswith("## "):
            heading = re.fullmatch(r"## (.+) \{#([a-z][a-z0-9-]*)\}", line)
            if not heading or heading[2] in sections:
                raise ValueError(f"Section needs a unique anchor {line!r}")
            title, key = heading.groups()
            sections[key] = escape(title)
            blocks.append(f'<h2 id="{key}">{escape(title)}</h2>')
        elif line.startswith("# "):
            blocks.append(f"<h1>{escape(line[2:])}</h1>")
        elif line.startswith("### "):
            blocks.append(f"<h3>{escape(line[4:])}</h3>")
        elif line.startswith("!["):
            blocks.append(illustration(line))
        elif line.startswith("- "):
            item = f"<li>{inline(line[2:])}</li>"
            if blocks and blocks[-1].endswith("</ul>"):
                blocks[-1] = blocks[-1][:-5] + item + "</ul>"
            else:
                blocks.append(f"<ul>{item}</ul>")
        else:
            blocks.append(f"<p>{inline(line)}</p>")
    contents = "\n".join(f'<a href="#{k}">{v}</a>' for k, v in sections.items())
    # Pair consecutive screenshots without allowing raw markup in the manual.
    paired = []
    for block in blocks:
        if block.startswith("<figure>") and paired and paired[-1].startswith("<figure>"):
            block = '<div class="screenshots">' + paired.pop() + block + '</div>'
        paired.append(block)
    return contents, "\n".join(paired)


def frame(output, title, description):
    home = (ROOT / "docs" / "home.html").read_text(encoding="utf-8")
    header = home[:home.index("</header>") + len("</header>")]
    header = re.sub(r"<title>.*?</title>", f"<title>OpenBHD | {title}</title>", header)
    header = re.sub(r'<script[^>]*src="gallery\.js"[^>]*></script>', "", header)
    header = re.sub(r'<meta name="description".*?>', f'<meta name="description" content="{description}">', header)
    header = header.replace('href="https://openbhd.github.io/"', f'href="https://openbhd.github.io/{output}"')
    if output == 'docs.html':
        header = header.replace('mark.svg', 'icons/book-open.svg')
        header = header.replace('href="docs.html"', 'aria-current="page" href="docs.html"')
    footer = home[home.index("<footer" if output == "privacy.html" else '<dialog class="viewer"'):]
    return header, footer


def build_editor():
    version = "0.2.0"
    header, footer = frame("editor.html", "Mission editor",
        "Download OpenBHD Editor for Windows or Linux. Create missions, edit terrain and test patrol routes for Black Hawk Down and Team Sabre.")
    header = header.replace('href="editor.html"', 'aria-current="page" href="editor.html"')
    header = header.replace("BH13.webp", "manual/editor.webp")
    header = header.replace("</head>", '<link rel="stylesheet" href="editor.css"></head>')
    header = header[:header.index('<div class="notice">')] + (
        '<div class="notice"><div class="wrap"><strong>In development</strong>'
        '<span>Use copies of your missions. The editor requires your own game files.</span></div></div></header>')
    body = (ROOT / "docs/editor.html").read_text(encoding="utf8")
    body = body.replace("VERSION", version)
    body = body.replace("RELEASE", f"https://github.com/OpenBHD/OpenBHD-Editor/releases/download/v{version}")
    (PUBLIC / "editor.html").write_text(header + body + footer, encoding="utf8")


def build(name, output, title, description):
    source = (ROOT / "docs" / name).read_text(encoding="utf-8")
    contents, body = render(source)
    header, footer = frame(output, title, description)
    header = header.replace("</head>", '<link rel="stylesheet" href="manual.css"></head>')
    page = f"""{header}
<main class="paper" id="content"><div class="wrap docs">
<aside aria-label="Contents"><small>Contents</small>
{contents}
</aside>
<article>
{body}
</article>
</div></main>
{footer}"""
    (PUBLIC / output).write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build_editor()
    build("manual.md", "docs.html", "Field manual",
          "Play OpenBHD on Windows or Linux, start a LAN game and use the mission editor.")
    build("privacy.md", "privacy.html", "Privacy policy",
          "What OpenBHD stores locally, what multiplayer hosts receive and how to control optional crash reports.")
