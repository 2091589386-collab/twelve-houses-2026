#!/usr/bin/env python3
"""把单文件 index.html 内嵌的 base64 图片/字体拆成独立静态文件，输出到 dist/。

用法: python3 tools/split_site.py [源文件] [输出目录]
默认: index.html -> dist/
页面运行时引用改为相对路径 _assets/img/<hash>.<ext>，可直接放在任意子路径下。
"""
import base64, hashlib, os, re, shutil, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "index.html"
OUT = sys.argv[2] if len(sys.argv) > 2 else "dist"

DATA_RE = re.compile(r"data:((?:image|font)/[a-z0-9.+-]+);base64,([A-Za-z0-9+/=]+)")
EXT = {
    "image/webp": "webp",
    "image/jpeg": "jpg",
    "image/jpg": "jpg",
    "image/png": "png",
    "image/gif": "gif",
    "image/svg+xml": "svg",
    "font/woff2": "woff2",
    "font/woff": "woff",
    "font/ttf": "ttf",
}


def main():
    html = open(SRC, encoding="utf-8").read()
    os.makedirs(os.path.join(OUT, "_assets", "img"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "_assets", "font"), exist_ok=True)

    seen = {}
    written = {}
    counts = {"img": 0, "font": 0}

    def repl(m):
        mime, b64 = m.group(1), m.group(2)
        raw = base64.b64decode(b64, validate=True)
        ext = EXT.get(mime, "bin")
        kind = "font" if mime.startswith("font/") else "img"
        h = hashlib.sha256(raw).hexdigest()[:16]
        name = f"{h}.{ext}"
        rel = f"_assets/{kind}/{name}"
        if h in seen:
            assert seen[h] == rel
        else:
            seen[h] = rel
            path = os.path.join(OUT, rel)
            if not (os.path.exists(path) and os.path.getsize(path) == len(raw)):
                with open(path, "wb") as f:
                    f.write(raw)
                counts[kind] += 1
            written[rel] = len(raw)
        return rel

    out = DATA_RE.sub(repl, html)

    leftover = DATA_RE.search(out)
    assert not leftover, "仍残留 base64 数据: " + leftover.group(0)[:60]

    # 隐私与缓存响应头（Cloudflare Pages）
    with open(os.path.join(OUT, "_headers"), "w", encoding="utf-8") as f:
        f.write("/*\n  X-Robots-Tag: noindex, nofollow\n/_assets/*\n  Cache-Control: public, max-age=31536000, immutable\n")
    for name in ("robots.txt",):
        if os.path.exists(name):
            shutil.copyfile(name, os.path.join(OUT, name))

    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)

    total = sum(written.values())
    print(f"index.html: {len(html.encode('utf-8'))/1024/1024:.2f} MB -> {len(out.encode('utf-8'))/1024/1024:.2f} MB")
    print(f"assets: {len(written)} files ({counts['img']} new images, {counts['font']} new fonts), {total/1024/1024:.2f} MB")
    print(f"largest asset: {max(written.items(), key=lambda kv: kv[1])[0]} {max(written.values())/1024/1024:.2f} MB")


if __name__ == "__main__":
    main()
