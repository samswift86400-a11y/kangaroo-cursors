"""读取 masters/*.png，按热点表导出内嵌五档分辨率的 .cur 到 cursors/。"""
import os
from PIL import Image
from cur_encode import save_cur

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER_DIR = os.path.join(ROOT, "cursor_assets", "masters")
CUR_DIR = os.path.join(ROOT, "cursors")

# 256 基准热点，与 Windows 各指针角色对应
HOTSPOTS = {
    "normal_select": (18, 18),
    "text_select": (128, 128),
    "link_select": (18, 18),
    "working_in_background": (77, 130),
    "vertical_resize": (128, 128),
    "horizontal_resize": (128, 128),
    "diagonal_resize_nwse": (128, 128),
    "diagonal_resize_nesw": (128, 128),
    "move": (128, 128),
    "help_select": (18, 18),
    "unavailable": (126, 123),
    "busy": (75, 138),
    "alternate_select": (128, 18),
    "precision_select": (128, 128),
    "handwriting": (18, 18),
    "location_select": (125, 238),
    "person_select": (128, 128),
}

os.makedirs(CUR_DIR, exist_ok=True)

for name, hs in HOTSPOTS.items():
    master = Image.open(os.path.join(MASTER_DIR, f"{name}.png")).convert("RGBA")
    out = os.path.join(CUR_DIR, f"{name}.cur")
    save_cur(out, master, hotspot256=hs)
    print("cur:", name, os.path.getsize(out))

print("done, cursors:", len(HOTSPOTS))
