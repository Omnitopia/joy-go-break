#!/usr/bin/env python3
"""弹出全家提醒窗口。
tkinter 负责展示头像+文案+倒计时，60秒后弹 osascript 确认框。
Joy点确认后 tkinter 才关闭。
"""
import subprocess
import threading
import tkinter as tk
from pathlib import Path
from PIL import Image, ImageTk

from messages import pick, AVATAR_MAP

ASSETS = Path(__file__).parent / "assets"
BG = "#FAF8F5"
TEXT_COLOR = "#3E3832"
MUTED = "#8B7E74"
COUNTDOWN = 60


def show() -> None:
    msg = pick()
    role = msg["role"]
    color = msg["color"]
    text = msg["text"]
    avatar_file = AVATAR_MAP.get(role, "omni.png")

    root = tk.Tk()
    root.title("OmniTopia · Joy专属提醒")
    root.configure(bg=BG)
    root.resizable(False, False)

    w, h = 480, 200
    x = (root.winfo_screenwidth() - w) // 2
    y = (root.winfo_screenheight() - h) // 2
    root.geometry(f"{w}x{h}+{x}+{y}")
    root.attributes("-topmost", True)

    # 顶部色条
    tk.Frame(root, bg=color, height=4).pack(fill="x")

    body = tk.Frame(root, bg=BG, padx=24, pady=20)
    body.pack(fill="both", expand=True)

    # 头像
    try:
        img = Image.open(ASSETS / avatar_file).resize((72, 72), Image.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        lbl = tk.Label(body, image=photo, bg=BG)
        lbl.image = photo
        lbl.grid(row=0, column=0, rowspan=3, padx=(0, 18), sticky="n")
    except Exception:
        pass

    # 角色名
    tk.Label(body, text=f"{msg['emoji']} {role}",
             font=("PingFang SC", 13, "bold"),
             fg=color, bg=BG, anchor="w").grid(row=0, column=1, sticky="w")

    # 文案
    tk.Label(body, text=text,
             font=("PingFang SC", 13),
             fg=TEXT_COLOR, bg=BG,
             wraplength=340, justify="left", anchor="w").grid(
                 row=1, column=1, sticky="w", pady=(6, 0))

    # 倒计时小字
    timer_var = tk.StringVar(value=f"请起身活动，{COUNTDOWN} 秒后继续...")
    tk.Label(body, textvariable=timer_var,
             font=("PingFang SC", 11),
             fg=MUTED, bg=BG, anchor="w").grid(
                 row=2, column=1, sticky="w", pady=(10, 0))

    remaining = [COUNTDOWN]

    def tick():
        remaining[0] -= 1
        if remaining[0] > 0:
            timer_var.set(f"请起身活动，{remaining[0]} 秒后继续...")
            root.after(1000, tick)
        else:
            timer_var.set("时间到！请点击确认框继续 ～")
            root.after(500, show_confirm)

    def show_confirm():
        def run():
            script = (
                'display dialog "活动完了吗？可以继续啦！" '
                'with title "OmniTopia · Joy专属提醒" '
                'buttons {"继续工作！"} default button 1'
            )
            subprocess.run(["osascript", "-e", script], check=False)
            root.after(0, close)
        threading.Thread(target=run, daemon=True).start()

    def close():
        root.quit()
        root.destroy()

    root.after(1000, tick)
    root.mainloop()


if __name__ == "__main__":
    show()
