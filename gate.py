#!/usr/bin/env python3
"""UserPromptSubmit hook：时间到了弹窗提醒Joy起身。

Exit 0 = prompt 放行。
失败时 fail-open，绝不锁死。
"""
import json
import os
import subprocess
import sys
import time
import traceback
from pathlib import Path

DATA_DIR = Path.home() / ".joy-go-break"
STATE_FILE = DATA_DIR / "state.json"
LOG_FILE = DATA_DIR / "gate.log"
INTERVAL_MIN = 30    # 每隔多少分钟提醒一次
IDLE_RESET_MIN = 240  # 超过这么久没操作，重置计时不弹窗（避免睡觉回来被催）


def log(msg: str) -> None:
    try:
        DATA_DIR.mkdir(exist_ok=True)
        with LOG_FILE.open("a") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}\n")
    except OSError:
        pass


def load_state() -> dict:
    try:
        return json.loads(STATE_FILE.read_text())
    except Exception:
        return {"last_ts": 0}


def save_state(state: dict) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    STATE_FILE.write_text(json.dumps(state))


def main() -> int:
    if os.environ.get("JOY_GATE_OFF") == "1":
        return 0

    try:
        payload = json.load(sys.stdin)
    except Exception:
        payload = {}

    prompt = (payload.get("prompt") or "").strip()
    if prompt.startswith("/joy"):
        return 0

    state = load_state()
    now = time.time()
    last = state.get("last_ts", 0)

    if last <= 0:
        # 第一次：记录时间，不打扰
        state["last_ts"] = now
        save_state(state)
        return 0

    elapsed_min = (now - last) / 60
    if elapsed_min < INTERVAL_MIN:
        return 0

    if elapsed_min >= IDLE_RESET_MIN:
        # 太久没用了（睡觉/出门），重置计时，不打扰
        log(f"空闲重置（距上次 {elapsed_min:.1f} 分钟）")
        state["last_ts"] = now
        save_state(state)
        return 0

    # 时间到了，弹窗
    log(f"提醒触发（距上次 {elapsed_min:.1f} 分钟）")
    state["last_ts"] = now
    save_state(state)

    script = Path(__file__).parent / "popup.py"
    subprocess.run([sys.executable, str(script)], check=False)

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        log("FAIL-OPEN:\n" + traceback.format_exc())
        sys.exit(0)
