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

# 检查 Pillow
if ! python3 -c "from PIL import Image" &>/dev/null; then
    echo "📦 正在安装 Pillow..."
    pip3 install Pillow --quiet
fi

# 创建数据目录
mkdir -p "$DATA_DIR"

# 注册 hook 到 Claude Code settings.json
if [ ! -f "$SETTINGS" ]; then
    echo "{}" > "$SETTINGS"
fi

# 备份 settings.json
cp "$SETTINGS" "$SETTINGS.joy-backup"

# 用 Python 写入 hook（安全处理 JSON）
python3 - <<EOF
import json
from pathlib import Path

settings_path = Path("$SETTINGS")
gate_path = "$SCRIPT_DIR/gate.py"

try:
    settings = json.loads(settings_path.read_text())
except Exception:
    settings = {}

hook_entry = {
    "matcher": "",
    "hooks": [
        {
            "type": "command",
            "command": f"python3 {gate_path}"
        }
    ]
}

hooks = settings.setdefault("hooks", {})
submit_hooks = hooks.setdefault("UserPromptSubmit", [])

# 检查是否已安装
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
echo "   点击「好的，我去活动一下！」就可以继续。"
echo ""
echo "   想暂时关闭？在终端运行：JOY_GATE_OFF=1"
echo ""
echo "   生日快乐，Joy！🦊🌿🧊"
echo ""
