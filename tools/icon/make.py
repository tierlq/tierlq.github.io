"""Sinh bộ icon web từ một hình khiên vàng có 3 vạch bậc tier (S, A, B).
Chạy: pip install resvg-py pillow; python3 tools/icon/make.py (từ gốc repo).
Tạo: favicon.svg, favicon.ico (16/32/48), apple-touch-icon.png (180),
icon-192.png, icon-512.png (purpose any), icon-maskable-192.png, icon-maskable-512.png.
Đổi hình thì nhớ tăng số ?v= ở thẻ icon trong index.html, 404.html, tools/seo/build.js, manifest.webmanifest
(sw.js lưu ảnh .png/.svg mãi theo đúng địa chỉ, không đổi ?v= thì người cũ vẫn thấy icon cũ)."""
import io, resvg_py
from PIL import Image

GOLD, BG = "#d9b56c", "#000"
SHIELD = "M16 2.5 L27 6 V15 C27 21.5 22.5 26 16 29.5 C9.5 26 5 21.5 5 15 V6 Z"

def svg(bars, scale=1.0, rx=7, full=False):
    """Lưới 32. bars = (y đầu, khoảng cách, cao, [dài 3 vạch]); full = nền đặc kín ô (iOS, maskable)."""
    y0, gap, h, ws = bars
    rects = "".join(f'<rect x="10" y="{y0 + i * gap:g}" width="{w:g}" height="{h:g}" rx="{h / 2:g}" fill="{BG}"/>' for i, w in enumerate(ws))
    t = f' transform="translate(16 16) scale({scale:g}) translate(-16 -16)"' if scale != 1 else ""
    bg = f'<rect width="32" height="32" fill="{BG}"/>' if full else f'<rect width="32" height="32" rx="{rx}" fill="{BG}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">{bg}<g{t}><path d="{SHIELD}" fill="{GOLD}"/>{rects}</g></svg>'

SMALL = (10, 6, 2, [12, 8, 4])   # vạch 2 đơn vị, toạ độ chẵn: nét sắc ở 16 px
LARGE = (10, 5, 3, [12, 8, 4])   # vạch dày hơn cho cỡ lớn

def png(s, z):
    return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s, width=z, height=z)))).convert("RGBA")

def main():
    fav = svg(SMALL)
    open("favicon.svg", "w").write(fav + "\n")
    png(svg(LARGE), 48).save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)],
                             append_images=[png(fav, 16), png(fav, 32)])
    png(svg(LARGE, .8, full=True), 180).convert("RGB").save("apple-touch-icon.png", optimize=True)
    for z in (192, 512):
        png(svg(LARGE, .88, rx=6), z).save(f"icon-{z}.png", optimize=True)
        png(svg(LARGE, .74, full=True), z).convert("RGB").save(f"icon-maskable-{z}.png", optimize=True)

if __name__ == "__main__":
    main()
