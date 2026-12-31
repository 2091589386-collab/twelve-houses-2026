#!/usr/bin/env python3
"""压缩 index.html 内嵌图片（一次性优化脚本，可重复执行）。

规则:
- 最长边超过 MAX_SIDE 的缩到 MAX_SIDE（Lanczos）
- 体积超过 MIN_BYTES 的重新编码为 WebP（quality 72, alpha_quality 95）
- 只有新文件比原文件小 8% 以上才替换；小图/贴纸保持原样，避免文字糊掉
"""
import base64, io, os, re, sys
from PIL import Image

MAX_SIDE = 1400
QUALITY = 72
MIN_BYTES = 120 * 1024
SRC = sys.argv[1] if len(sys.argv) > 1 else "index.html"

DATA_RE = re.compile(r"data:(image/[a-z0-9.+-]+);base64,([A-Za-z0-9+/=]+)")


def main():
    html = open(SRC, encoding="utf-8").read()
    st = {"n": 0, "kept": 0, "before": 0, "after": 0}

    def repl(m):
        mime, b64 = m.group(1), m.group(2)
        raw = base64.b64decode(b64, validate=True)
        st["n"] += 1
        st["before"] += len(raw)
        try:
            im = Image.open(io.BytesIO(raw))
            w, h = im.size
            scale = min(1.0, MAX_SIDE / max(w, h))
            if scale < 1.0 or len(raw) > MIN_BYTES:
                if scale < 1.0:
                    im = im.resize((max(1, round(w * scale)), max(1, round(h * scale))), Image.LANCZOS)
                out = io.BytesIO()
                im.save(out, "WEBP", quality=QUALITY, method=4, alpha_quality=95)
                new = out.getvalue()
                if len(new) < len(raw) * 0.92:
                    st["after"] += len(new)
                    return "data:image/webp;base64," + base64.b64encode(new).decode()
        except Exception as e:
            print("skip", e, file=sys.stderr)
        st["kept"] += 1
        st["after"] += len(raw)
        return m.group(0)

    out = DATA_RE.sub(repl, html)
    open(SRC, "w", encoding="utf-8").write(out)
    print(f"images={st['n']} kept={st['kept']} {st['before']/1048576:.2f}MB -> {st['after']/1048576:.2f}MB; file {len(html.encode())/1048576:.2f}MB -> {len(out.encode())/1048576:.2f}MB")


if __name__ == "__main__":
    main()
