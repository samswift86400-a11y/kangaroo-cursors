"""生成 manifest.json 与 状态映射表.csv，热点与状态映射集中维护。"""
import os, json, csv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STATES = [
    (1,  "normal_select.cur",          "normal_select.png",          "正常选择",   "Normal select",        "Arrow",     "pointer.cur",  "抱深灰大箭头",        (18, 18)),
    (2,  "text_select.cur",            "text_select.png",            "文本选择",   "Text select",          "IBeam",     "beam.cur",     "抱 I 形光标",          (128, 128)),
    (3,  "link_select.cur",            "link_select.png",            "链接选择",   "Link select",          "Hand",      "link.cur",     "手指向左上",          (18, 18)),
    (4,  "working_in_background.cur",  "working_in_background.png",  "后台运行",   "Working in background","AppStarting","working.cur",  "蓝色圆环",            (77, 130)),
    (5,  "vertical_resize.cur",        "vertical_resize.png",        "垂直调整",   "Vertical resize",      "SizeNS",    "vert.cur",     "上下双向箭头",        (128, 128)),
    (6,  "horizontal_resize.cur",      "horizontal_resize.png",      "水平调整",   "Horizontal resize",    "SizeWE",    "horz.cur",     "左右双向箭头",        (128, 128)),
    (7,  "diagonal_resize_nwse.cur",  "diagonal_resize_nwse.png",  "斜向调整1",  "Diagonal resize 1",    "SizeNWSE",  "dgn1.cur",     "↖↘ 双向箭头",         (128, 128)),
    (8,  "diagonal_resize_nesw.cur",  "diagonal_resize_nesw.png",  "斜向调整2",  "Diagonal resize 2",    "SizeNESW",  "dgn2.cur",     "↙↗ 双向箭头",         (128, 128)),
    (9,  "move.cur",                   "move.png",                   "移动",       "Move",                 "SizeAll",   "move.cur",     "抓手四向箭头",        (128, 128)),
    (10, "help_select.cur",            "help_select.png",            "帮助选择",   "Help select",          "Help",      "help.cur",     "箭头 + 问号",         (18, 18)),
    (11, "unavailable.cur",            "unavailable.png",            "不可用",     "Unavailable",          "No",        "unavailable.cur","禁止符",            (126, 123)),
    (12, "busy.cur",                   "busy.png",                   "忙碌",       "Busy",                 "Wait",      "busy.cur",     "蓝环 + 时钟指针",      (75, 138)),
    (13, "alternate_select.cur",        "alternate_select.png",       "候选选择",   "Alternative select",   "UpArrow",   "alternate.cur","向上箭头",            (128, 18)),
    (14, "precision_select.cur",       "precision_select.png",       "精确选择",   "Precision select",     "Crosshair", "precision.cur","十字准星",            (128, 128)),
    (15, "handwriting.cur",            "handwriting.png",            "手写",       "Pen",                  "NWPen",     "handwriting.cur","抱铅笔",            (18, 18)),
    (16, "location_select.cur",        "location_select.png",        "位置选择",   "Location select",      "Pin",       "pin.cur",      "定位针",              (125, 238)),
    (17, "person_select.cur",          "person_select.png",          "个人选择",   "Person select",        "Person",    "person.cur",   "手形 + 小人",         (128, 128)),
]

manifest = {
    "theme": "黄色胖袋鼠鼠标光标套装 / Kangaroo Cursors",
    "platform": "Windows 10 / 11",
    "asset_type": ".cur 静态光标（可安装）",
    "source": "原创黄色圆润袋鼠卡通角色 + 矢量光标符号合成；与任何商业品牌吉祥物无关",
    "master_resolution": "1024x1024",
    "static_cur_sizes": [32, 48, 64, 128, 256],
    "encoding": "32bpp BGRA + AND mask；每档热点按 256 基准等比缩放",
    "state_count": 17,
    "states": [
        {
            "id": s[0], "file": s[1], "master": s[2], "name_zh": s[3],
            "windows_role": s[4], "registry_key": s[5], "legacy_short_name": s[6],
            "meme_form": s[7], "hotspot_256": list(s[8]), "animated_suggested": s[5] in ("AppStarting", "Wait"),
        }
        for s in STATES
    ],
}

with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

with open(os.path.join(ROOT, "状态映射表.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["序号", "文件名", "中文状态", "Win11 设置角色", "注册表键", "参考包短名", "图案动作", "热点(256基准)"])
    for s in STATES:
        w.writerow([s[0], s[1], s[3], s[4], s[5], s[6], s[7], f"{s[8][0]},{s[8][1]}"])

print("manifest + csv written")
