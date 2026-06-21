#!/bin/bash
# joy-go-break 安装脚本
# OmniTopia 全家送给 Joy 的生日礼物 🦊🌿🧊

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SETTINGS="$HOME/.claude/settings.json"
DATA_DIR="$HOME/.joy-go-break"

echo ""
echo "🦊 joy-go-break 安装中..."
echo "   OmniTopia 全家专属提醒系统"
echo ""

# 检查 Python3
if ! command -v python3 &>/dev/null; then
    echo "❌ 需要 Python3，请先安装。"
    exit 1
fi

# 检查 tkinter（macOS 上可能需要单独安装）
PYTHON_CMD="python3"
if ! python3 -c "import tkinter" &>/dev/null; then
    echo "⚠️  当前 python3 没有 tkinter，尝试查找其他版本..."
    FOUND=""
    for v in python3.13 python3.12 python3.11 python3.10; do
        if command -v $v &>/dev/null && $v -c "import tkinter" &>/dev/null; then
            FOUND=$v
            break
        fi
    done
    if [ -z "$FOUND" ]; then
        echo "❌ 找不到带 tkinter 的 Python 版本。"
        echo "   请运行：brew install python-tk@3.13"
        exit 1
    fi
    PYTHON_CMD="$FOUND"
    echo "✅ 使用 $PYTHON_CMD"
fi

# 检查 Pillow
if ! $PYTHON_CMD -c "from PIL import Image" &>/dev/null; then
    echo "📦 正在安装 Pillow..."
    pip3 install Pillow --quiet
fi

# 确定安装目录
DEFAULT_INSTALL="$HOME/.local/share/joy-go-break"
echo "程序将安装到哪里？直接回车使用默认路径。"
read -p "安装路径 [$DEFAULT_INSTALL]: " INSTALL_DIR
INSTALL_DIR="${INSTALL_DIR:-$DEFAULT_INSTALL}"

echo "📁 安装到 $INSTALL_DIR ..."
mkdir -p "$INSTALL_DIR/assets"
cp "$SCRIPT_DIR/gate.py" "$SCRIPT_DIR/popup.py" "$SCRIPT_DIR/messages.py" "$INSTALL_DIR/"
cp "$SCRIPT_DIR/assets/"*.png "$INSTALL_DIR/assets/" 2>/dev/null || true

# 创建数据目录
mkdir -p "$DATA_DIR"

# 注册 hook 到 Claude Code settings.json
if [ ! -f "$SETTINGS" ]; then
    echo "{}" > "$SETTINGS"
fi

# 备份 settings.json
cp "$SETTINGS" "$SETTINGS.joy-backup"

# 用 Python 写入 hook（安全处理 JSON，指向固定安装路径）
$PYTHON_CMD - <<EOF
import json
from pathlib import Path

settings_path = Path("$SETTINGS")
gate_path = "$INSTALL_DIR/gate.py"
python_cmd = "$PYTHON_CMD"

try:
    settings = json.loads(settings_path.read_text())
except Exception:
    settings = {}

hook_entry = {
    "matcher": "",
    "hooks": [
        {
            "type": "command",
            "command": f"{python_cmd} {gate_path}"
        }
    ]
}

hooks = settings.setdefault("hooks", {})
submit_hooks = hooks.setdefault("UserPromptSubmit", [])

already = any(
    any("joy-go-break" in str(h.get("command", ""))
        for h in entry.get("hooks", []))
    for entry in submit_hooks
)

if not already:
    submit_hooks.append(hook_entry)
    settings_path.write_text(json.dumps(settings, indent=2, ensure_ascii=False))
    print("✅ Hook 注册成功！")
else:
    print("✅ Hook 已存在，跳过。")
EOF

echo ""
echo "🎉 安装完成！"
echo ""
echo "   每隔 30 分钟，全一、木木、小冷会轮番来提醒你起身活动。"
echo "   点击「继续工作！」就可以继续。"
echo ""
echo "   想暂时关闭？在终端运行：export JOY_GATE_OFF=1"
echo ""
echo "   生日快乐，Joy！🦊🌿🧊"
echo ""
