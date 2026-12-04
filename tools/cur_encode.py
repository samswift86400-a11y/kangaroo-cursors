"""
CUR 编码器：把一张 RGBA 母版导出为内嵌多分辨率的 Windows 静态光标 (.cur)。

CUR / ICO 容器：
  - ICONDIR: reserved=0, type=2 (CUR), count
  - ICONDIRENTRY (CUR): width,height,colorCount=0,reserved=0,
    wXHotspot(uint16), wYHotspot(uint16), bytesInRes, imageOffset
  - 图像数据: BITMAPINFOHEADER(40B) + BGRA 像素(自底向上) + 1bpp AND mask(全0)

热点以 256px 母版为基准给出 (hx256, hy256)，编码器按各档尺寸等比换算。
"""
import struct
from PIL import Image

SIZES = [32, 48, 64, 128, 256]


def _encode_bitmap(img: Image.Image) -> bytes:
    w, h = img.size
    img = img.convert("RGBA")
    px = img.load()
    # BGRA, bottom-up rows
    rows = bytearray()
    for y in range(h - 1, -1, -1):
        for x in range(w):
            r, g, b, a = px[x, y]
            rows += bytes((b, g, r, a))
    # AND mask: 1bpp, 每行补齐到 4 字节，全 0（32bpp 已带 alpha）
    mask_row_bytes = ((w + 31) // 32) * 4
    and_mask = b"\x00" * (mask_row_bytes * h)
    # BITMAPINFOHEADER
    header = struct.pack(
        "<IiiHHIIiiII",
        40,          # biSize
        w,           # biWidth
        h * 2,       # biHeight (XOR + AND)
        1,           # biPlanes
        32,          # biBitCount
        0,           # biCompression
        0,           # biSizeImage
        0, 0, 0, 0,  # 分辨率/颜色信息忽略
    )
    return header + bytes(rows) + and_mask


def save_cur(path: str, master: Image.Image, hotspot256=(128, 128)):
    """master: 方形 RGBA 母版（建议 1024）。hotspot256: 256 基准热点。"""
    images = []
    for size in SIZES:
        images.append(master.resize((size, size), Image.LANCZOS))

    # 先编码所有位图，记录各自字节
    bitmaps = [_encode_bitmap(im) for im in images]

    count = len(SIZES)
    dir_size = 6 + count * 16

    entries = bytearray()
    offset = dir_size
    bitmap_blobs = []
    for size, blob, im in zip(SIZES, bitmaps, images):
        w, h = size, size
        hx = round(hotspot256[0] * size / 256)
        hy = round(hotspot256[1] * size / 256)
        entries += struct.pack(
            "<BBBBHHII",
            w if w < 256 else 0,   # 256 记 0
            h if h < 256 else 0,
            0, 0,                  # colorCount, reserved
            hx, hy,                # CUR 热点
            len(blob),
            offset,
        )
        bitmap_blobs.append(blob)
        offset += len(blob)

    header = struct.pack("<HHH", 0, 2, count)
    with open(path, "wb") as f:
        f.write(header)
        f.write(entries)
        for blob in bitmap_blobs:
            f.write(blob)
    return path


if __name__ == "__main__":
    # 自测：生成一张测试图并导出，校验容器头
    test = Image.new("RGBA", (256, 256), (255, 200, 40, 255))
    save_cur("/tmp/selftest.cur", test, hotspot256=(18, 18))
    data = open("/tmp/selftest.cur", "rb").read()
    reserved, ctype, cnt = struct.unpack("<HHH", data[:6])
    assert reserved == 0 and ctype == 2 and cnt == len(SIZES), (reserved, ctype, cnt)
    print("CUR self-test OK, bytes:", len(data), "frames:", cnt)
