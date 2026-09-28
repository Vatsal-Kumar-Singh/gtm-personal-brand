"""Try to fetch brand logos for the tool-stack slide.

Tries several public sources per domain, keeps the best result, reports what it
actually got so the design can be decided on evidence rather than hope.

    python fetch_logos.py
"""

import io
import pathlib
import urllib.request

OUT = pathlib.Path(__file__).parent / "assets" / "logos"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

TOOLS = [
    ("apollo", "apollo.io"),
    ("clay", "clay.com"),
    ("instantly", "instantly.ai"),
    ("dripify", "dripify.io"),
    ("claude", "claude.ai"),
    ("openai", "openai.com"),      # Whisper has no mark of its own
    ("avoma", "avoma.com"),
]


def candidates(domain: str):
    return [
        (f"https://{domain}/favicon.svg", "svg"),
        (f"https://{domain}/logo.svg", "svg"),
        (f"https://logo.clearbit.com/{domain}?size=512", "png"),
        (f"https://www.google.com/s2/favicons?domain={domain}&sz=256", "png"),
        (f"https://{domain}/apple-touch-icon.png", "png"),
        (f"https://{domain}/favicon.ico", "ico"),
    ]


def get(url: str, timeout: int = 12):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        if r.status != 200:
            return None
        return r.read()


def describe(data: bytes, ext: str) -> str:
    if ext == "svg":
        return "vector"
    try:
        from PIL import Image

        im = Image.open(io.BytesIO(data))
        return f"{im.size[0]}x{im.size[1]}"
    except Exception:
        return "unreadable"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    print(f"{'tool':<11}{'result':<14}{'size':<13}source")
    print("-" * 74)
    got = {}
    for name, domain in TOOLS:
        best = None
        for url, ext in candidates(domain):
            try:
                data = get(url)
            except Exception:
                continue
            if not data or len(data) < 200:
                continue
            if ext == "svg" and b"<svg" not in data[:2000].lower():
                continue
            desc = describe(data, ext)
            if desc == "unreadable":
                continue
            best = (data, ext, desc, url)
            break
        if best:
            data, ext, desc, url = best
            path = OUT / f"{name}.{ext}"
            path.write_bytes(data)
            got[name] = (ext, desc)
            src = url.split("/")[2]
            print(f"{name:<11}{'OK':<14}{desc:<13}{src}")
        else:
            print(f"{name:<11}{'FAILED':<14}{'-':<13}nothing usable")

    print()
    usable = [k for k, (e, d) in got.items()
              if e == "svg" or (d != "unreadable" and int(d.split("x")[0]) >= 128)]
    print(f"usable at carousel scale (vector or >=128px): {len(usable)}/{len(TOOLS)}")
    if usable:
        print("  " + ", ".join(usable))
    weak = [k for k in got if k not in usable]
    if weak:
        print("  too small to enlarge: " + ", ".join(weak))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
