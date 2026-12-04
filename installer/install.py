# -*- coding: utf-8 -*-
"""
袋鼠光标单文件安装器
双击运行：自动释放内嵌光标 -> 写入当前用户指针方案 -> 刷新系统指针。
无控制台、无需手动解压或跑脚本。
"""
import os
import sys
import shutil
import winreg
import ctypes

# Windows 指针注册表名 -> 光标文件名
CURSOR_MAP = [
    ("Arrow",              "normal_select.cur"),
    ("Help",               "help_select.cur"),
    ("AppStarting",        "working_in_background.cur"),
    ("Wait",               "busy.cur"),
    ("Crosshair",          "precision_select.cur"),
    ("IBeam",              "text_select.cur"),
    ("NWPen",              "handwriting.cur"),
    ("No",                 "unavailable.cur"),
    ("SizeNS",             "vertical_resize.cur"),
    ("SizeWE",             "horizontal_resize.cur"),
    ("SizeNWSE",           "diagonal_resize_nwse.cur"),
    ("SizeNESW",           "diagonal_resize_nesw.cur"),
    ("SizeAll",            "move.cur"),
    ("UpArrow",            "alternate_select.cur"),
    ("Hand",               "link_select.cur"),
    ("Pin",                "location_select.cur"),
    ("Person",             "person_select.cur"),
]

SPI_SETCURSORS = 0x201
SPIF_UPDATEINFODRAW = 0x03


def resource_path(name: str) -> str:
    """PyInstaller 解压目录或脚本目录下的内嵌资源路径。"""
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, "cursors", name)


def target_dir() -> str:
    return os.path.join(os.environ["LOCALAPPDATA"],
                         r"Microsoft\Windows\Cursors\KangarooCursors")


def install() -> None:
    dest = target_dir()
    os.makedirs(dest, exist_ok=True)

    # 释放内嵌光标
    for _, fname in CURSOR_MAP:
        src = resource_path(fname)
        if not os.path.exists(src):
            raise FileNotFoundError(f"缺少内嵌光标: {fname}")
        shutil.copy2(src, os.path.join(dest, fname))

    # 写入当前用户指针注册表
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Cursors") as key:
        for reg_name, fname in CURSOR_MAP:
            winreg.SetValueEx(key, reg_name, 0, winreg.REG_SZ,
                              os.path.join(dest, fname))
        winreg.SetValueEx(key, "Scheme", 0, winreg.REG_SZ, "KangarooCursors")

    # 刷新系统指针
    ctypes.windll.user32.SystemParametersInfoW(SPI_SETCURSORS, 0, None, SPIF_UPDATEINFODRAW)


def restore_default() -> None:
    """恢复 Windows 默认指针方案。"""
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Cursors") as key:
        for reg_name, _ in CURSOR_MAP:
            try:
                winreg.DeleteValue(key, reg_name)
            except FileNotFoundError:
                pass
    ctypes.windll.user32.SystemParametersInfoW(SPI_SETCURSORS, 0, None, SPIF_UPDATEINFODRAW)


def main() -> None:
    MB_OK = 0x00
    MB_ICONINFORMATION = 0x40
    MB_ICONERROR = 0x10
    try:
        install()
        ctypes.windll.user32.MessageBoxW(
            0,
            "黄色胖袋鼠光标已经应用到系统指针。\n\n"
            "如需恢复默认：鼠标属性 → 指针 → 方案，改回「Windows 默认」即可。",
            "袋鼠光标安装完成", MB_OK | MB_ICONINFORMATION)
    except Exception as exc:  # noqa: BLE001
        ctypes.windll.user32.MessageBoxW(
            0, f"光标应用过程中出错：\n{exc}", "安装失败", MB_OK | MB_ICONERROR)
        sys.exit(1)


if __name__ == "__main__":
    main()
