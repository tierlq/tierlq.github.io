"""Sinh bộ icon web: chữ S đậm màu đen trên ô vàng (huy hiệu "tier S"), một khối, tương phản mạnh,
nổi trên cả tab sáng và tab tối, nhận ra ở 16 px.
Chữ S là nét của font Inter Display Black (giấy phép SIL OFL 1.1), đã đổi thành đường vẽ nên không cần font khi xem.
Chạy: pip install resvg-py pillow; python3 tools/icon/make.py (từ gốc repo).
Tạo: favicon.svg, favicon.ico (16/32/48), apple-touch-icon.png (180),
icon-192.png, icon-512.png (purpose any), icon-maskable-192.png, icon-maskable-512.png.
Đổi hình thì nhớ tăng số ?v= ở thẻ icon trong index.html, 404.html, tools/seo/build.js, manifest.webmanifest
(sw.js lưu ảnh .png/.svg mãi theo đúng địa chỉ, không đổi ?v= thì người cũ vẫn thấy icon cũ)."""
import io, resvg_py
from PIL import Image

TOP, BOTTOM, INK = "#ffd978", "#e0a93a", "#000"
S_PATH = "M704 24C1108 24 1339 -154 1339 -466C1339 -704 1194 -836 852 -899L732 -921C577 -949 510 -987 510 -1058C510 -1133 592 -1186 709 -1186C833 -1186 916 -1122 926 -1018H1308C1298 -1330 1073 -1514 701 -1514C339 -1514 92 -1321 92 -1038C92 -817 248 -664 536 -609L684 -581C852 -549 928 -507 928 -435C928 -357 840 -304 709 -304C558 -304 463 -375 457 -496H64C64 -161 291 24 704 24Z"
S_BOX = (64, -1514, 1339, 24)  # khung chữ S theo đơn vị font

def svg(box, rx=7, full=False):
    """Lưới 32. box = (x, y, rộng, cao) để đặt chữ S; full = nền kín ô (iOS và maskable tự bo góc)."""
    x0, y0, x1, y1 = S_BOX
    bx, by, bw, bh = box
    k = min(bw / (x1 - x0), bh / (y1 - y0))
    tx = bx + (bw - (x1 - x0) * k) / 2 - x0 * k
    ty = by + (bh - (y1 - y0) * k) / 2 - y0 * k
    grad = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{TOP}"/>'
            f'<stop offset="1" stop-color="{BOTTOM}"/></linearGradient></defs>')
    bg = f'<rect width="32" height="32" fill="url(#g)"/>' if full else f'<rect width="32" height="32" rx="{rx}" fill="url(#g)"/>'
    s = f'<path transform="translate({tx:.3f} {ty:.3f}) scale({k:.5f})" d="{S_PATH}" fill="{INK}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">{grad}{bg}{s}</svg>'

def png(s, z):
    return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s, width=z, height=z)))).convert("RGBA")

def main():
    tab = svg((7, 4, 18, 24))                 # tab trình duyệt: chữ lớn hết cỡ
    open("favicon.svg", "w").write(tab + "\n")
    png(tab, 48).save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)],
                      append_images=[png(tab, 16), png(tab, 32)])
    png(svg((9, 6.5, 14, 19), full=True), 180).convert("RGB").save("apple-touch-icon.png", optimize=True)
    for z in (192, 512):
        png(svg((8, 5.5, 16, 21), rx=7), z).save(f"icon-{z}.png", optimize=True)
        png(svg((10, 7.5, 12, 17), full=True), z).convert("RGB").save(f"icon-maskable-{z}.png", optimize=True)

if __name__ == "__main__":
    main()
