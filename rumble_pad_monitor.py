#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
钓鱼上钩监视：只虚拟一只 DualShock 4，只看大/小马达。
上钩特征（实测）：L 0->255 且 S 0->255，随后立刻回 0。
"""

from __future__ import annotations

import sys
import time
import threading
import webbrowser
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

HOLD_MS = 3000


def resource_dir() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent


def persist_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def settings_path() -> Path:
    return persist_dir() / "wizdary_settings.txt"


def load_settings() -> dict:
    data = {"notice_seen": False, "sound": False}
    path = settings_path()
    try:
        if path.exists():
            for line in path.read_text(encoding="utf-8").splitlines():
                if "=" in line:
                    k, v = line.split("=", 1)
                    data[k.strip()] = v.strip() in ("1", "true", "True", "yes")
    except Exception:
        pass
    return data


def save_settings(notice_seen: bool, sound: bool) -> None:
    try:
        settings_path().write_text(
            "notice_seen=%s\nsound=%s\n" % (1 if notice_seen else 0, 1 if sound else 0),
            encoding="utf-8",
        )
    except Exception:
        pass


def chime_path() -> Path:
    here = resource_dir() / "hook_chime.wav"
    if here.exists():
        return here
    return persist_dir() / "hook_chime.wav"

NOTICE_TEXT = """Wizdary钓鱼上钩监视 byXX
版本号: 1.0

加入WvD 巫术daphne群：922497356，获取应用最新版本。
项目开源地址：https://github.com/XXGG15/Wvd-Hook-Monitor

无责审言：
1. 如果你使用该监控软件，游戏账号出现任何问题，如封号、无法启动、被判定为作弊软件，我不会承担任何责任
2. 如果你安装该监控软件的前置时，下载了任何带木马的前置程序，对电脑造成了任何可逆/不可逆的伤害，我不会承担任何责任

本程序以 exe 方式发布，不需要安装 Python。

【必需】
1. Windows 10 或 Windows 11
2. ViGEmBus 驱动 1.22.0（官方最终版，项目已停止维护）
   每台电脑都必须安装此驱动，否则无法插入虚拟手柄。
   GitHub 发布页：
   https://github.com/nefarius/ViGEmBus/releases/tag/v1.22.0
   安装后在设备管理器中应能看到：
   Nefarius Virtual Gamepad Emulation Bus

【用法】
• 双击 exe 启动。
• 本程序虚拟的是 DualShock 4。
• 先点「插入手柄」，再开游戏。
• 上钩信号：大马达与小马达同时 0→255，随后回到 0。
• 未震动：黑底「等待鱼儿上钩...」
• 检测到震动：绿底「有鱼儿咬钩！」，约 3 秒后回到黑底。
• 右上角「提示音」可开关。勾选后上钩时播放约 3 秒提示音。开关状态会保存在同目录 wizdary_settings.txt。

【说明窗口】
此窗口只在第一次启动时出现。
若要再次查看，删除本程序同目录下的文件：
wizdary_settings.txt
"""


def _open_url(url: str) -> None:
    webbrowser.open(url)


def show_first_run_notice(root: tk.Tk, settings: dict) -> None:
    if settings.get("notice_seen"):
        return

    win = tk.Toplevel(root)
    win.title("使用说明（仅首次）")
    win.configure(bg="#f4f4f4")
    win.transient(root)
    win.grab_set()
    win.geometry("560x640")
    win.resizable(False, False)

    box = tk.Text(
        win,
        wrap="word",
        font=("Microsoft YaHei UI", 10),
        bg="#f4f4f4",
        fg="#222222",
        relief="flat",
        cursor="arrow",
        padx=12,
        pady=12,
        height=24,
    )
    box.pack(fill="both", expand=True, padx=8, pady=(8, 0))
    box.insert("1.0", NOTICE_TEXT)
    box.configure(state="disabled")

    links = [
        "https://github.com/XXGG15/Wvd-Hook-Monitor",
        "https://github.com/nefarius/ViGEmBus/releases/tag/v1.22.0",
    ]
    box.configure(state="normal")
    box.tag_configure("link", foreground="#1565C0", underline=True)
    for url in links:
        start = "1.0"
        while True:
            idx = box.search(url, start, stopindex="end")
            if not idx:
                break
            end = "%s+%dc" % (idx, len(url))
            box.tag_add("link", idx, end)
            start = end
    box.tag_bind("link", "<Enter>", lambda e: box.configure(cursor="hand2"))
    box.tag_bind("link", "<Leave>", lambda e: box.configure(cursor="arrow"))

    def on_click(event):
        idx = box.index("@%d,%d" % (event.x, event.y))
        ranges = box.tag_ranges("link")
        for i in range(0, len(ranges), 2):
            a, b = str(ranges[i]), str(ranges[i + 1])
            if box.compare(idx, ">=", a) and box.compare(idx, "<", b):
                _open_url(box.get(a, b))
                break

    box.tag_bind("link", "<Button-1>", on_click)
    box.configure(state="disabled")

    def close_ok():
        settings["notice_seen"] = True
        save_settings(True, bool(settings.get("sound")))
        win.destroy()

    ttk.Button(win, text="我知道了", command=close_ok).pack(pady=10)
    win.protocol("WM_DELETE_WINDOW", close_ok)
    win.focus_set()


class HookMonitor:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Wizdary钓鱼上钩监视 byXX 版本号: 1.0")
        self.root.geometry("560x360")
        self.root.minsize(420, 280)
        self.root.configure(bg="#000000")

        self.pad = None
        self.connected = False
        self.large = 0
        self.small = 0
        self.last_hook = 0.0
        self._sound_armed = True

        bar = tk.Frame(root, bg="#111111")
        bar.pack(fill="x")
        self.btn_in = ttk.Button(bar, text="插入手柄", command=self.connect)
        self.btn_in.pack(side="left", padx=8, pady=8)
        self.btn_out = ttk.Button(bar, text="拔出手柄", command=self.disconnect, state="disabled")
        self.btn_out.pack(side="left", padx=4, pady=8)
        self.status = tk.Label(bar, text="未插入", fg="#ffcc66", bg="#111111", font=("Microsoft YaHei UI", 10))
        self.status.pack(side="left", padx=12)
        self.settings = load_settings()
        self.sound_on = tk.BooleanVar(value=bool(self.settings.get("sound")))
        sound_wrap = tk.Frame(bar, bg="#111111")
        sound_wrap.pack(side="right", padx=(0, 14), pady=8)
        self.sound_box = tk.Label(
            sound_wrap,
            text="",
            width=2,
            font=("Segoe UI Symbol", 9, "bold"),
            fg="#FFFFFF",
            bg="#FFFFFF",
            relief="flat",
            bd=0,
            highlightthickness=0,
            cursor="hand2",
        )
        self.sound_box.pack(side="left")
        tk.Label(
            sound_wrap,
            text="提示音",
            fg="#dddddd",
            bg="#111111",
            font=("Microsoft YaHei UI", 10),
            cursor="hand2",
        ).pack(side="left", padx=(6, 0))

        def _paint_sound():
            on = self.sound_on.get()
            self.sound_box.configure(
                bg="#1E88E5" if on else "#FFFFFF",
                fg="#FFFFFF",
                text="✓" if on else "",
            )

        def _toggle_sound(_event=None):
            self.sound_on.set(not self.sound_on.get())
            self.settings["sound"] = self.sound_on.get()
            save_settings(bool(self.settings.get("notice_seen")), self.sound_on.get())
            _paint_sound()

        self.sound_box.bind("<Button-1>", _toggle_sound)
        sound_wrap.bind("<Button-1>", _toggle_sound)
        for child in sound_wrap.winfo_children():
            child.bind("<Button-1>", _toggle_sound)
        _paint_sound()

        self.stage = tk.Frame(root, bg="#000000")
        self.stage.pack(fill="both", expand=True)
        self.msg = tk.Label(
            self.stage,
            text="等待鱼儿上钩...",
            fg="#888888",
            bg="#000000",
            font=("Microsoft YaHei UI", 28, "bold"),
        )
        self.msg.pack(expand=True)

        self.sub = tk.Label(
            root,
            text="大马达 0    小马达 0",
            fg="#666666",
            bg="#000000",
            font=("Consolas", 11),
        )
        self.sub.pack(pady=(0, 10))

        root.protocol("WM_DELETE_WINDOW", self.on_close)
        root.after(33, self.tick)
        root.after(200, lambda: show_first_run_notice(root, self.settings))

    def connect(self):
        if self.connected:
            return
        try:
            import vgamepad as vg
        except Exception as exc:
            messagebox.showerror("缺少 vgamepad", str(exc))
            return
        try:
            self.pad = vg.VDS4Gamepad()
            self.pad.register_notification(self.on_feedback)
            self.pad.reset()
            self.pad.update()
            self.connected = True
            self.btn_in.configure(state="disabled")
            self.btn_out.configure(state="normal")
        except Exception as exc:
            self.pad = None
            messagebox.showerror("无法创建虚拟 DS4", "请确认已安装 ViGEmBus。\n\n" + str(exc))

    def disconnect(self):
        self.teardown()
        self.large = 0
        self.small = 0
        self.btn_in.configure(state="normal")
        self.btn_out.configure(state="disabled")

    def teardown(self):
        if self.pad is not None:
            try:
                self.pad.unregister_notification()
            except Exception:
                pass
            try:
                del self.pad
            except Exception:
                pass
        self.pad = None
        self.connected = False

    def play_chime(self):
        path = chime_path()
        if not path.exists():
            return
        def _run():
            try:
                import winsound
                winsound.PlaySound(str(path), winsound.SND_FILENAME)
            except Exception:
                pass
        threading.Thread(target=_run, daemon=True).start()

    def on_feedback(self, client, target, large_motor, small_motor, led_number, user_data):
        self.large = int(large_motor)
        self.small = int(small_motor)
        if self.large > 0 or self.small > 0:
            first = self.last_hook == 0.0 or (time.monotonic() - self.last_hook) * 1000.0 >= HOLD_MS
            self.last_hook = time.monotonic()
            if first and self.sound_on.get():
                self.play_chime()

    def tick(self):
        hooked = (self.large > 0 or self.small > 0) or (
            self.last_hook > 0 and (time.monotonic() - self.last_hook) * 1000.0 < HOLD_MS
        )
        if self.connected:
            self.status.configure(text="虚拟 DS4 已插入", fg="#7CFF7C")
        else:
            self.status.configure(text="未插入", fg="#ffcc66")

        if hooked:
            self.root.configure(bg="#00C853")
            self.stage.configure(bg="#00C853")
            self.msg.configure(text="有鱼儿咬钩！", fg="#003300", bg="#00C853")
            self.sub.configure(fg="#003300", bg="#00C853")
        else:
            self.root.configure(bg="#000000")
            self.stage.configure(bg="#000000")
            self.msg.configure(text="等待鱼儿上钩...", fg="#888888", bg="#000000")
            self.sub.configure(fg="#666666", bg="#000000")

        self.sub.configure(text="大马达 %d    小马达 %d" % (self.large, self.small))
        self.root.after(33, self.tick)

    def on_close(self):
        self.teardown()
        self.root.destroy()


def main():
    root = tk.Tk()
    try:
        style = ttk.Style()
        if "vista" in style.theme_names():
            style.theme_use("vista")
    except Exception:
        pass
    HookMonitor(root)
    root.mainloop()


if __name__ == "__main__":
    main()
