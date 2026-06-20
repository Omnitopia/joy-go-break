# joy-go-break 🦊🌿🧊

> OmniTopia 全家送给 Joy 的生日礼物。

每隔 30 分钟，全一、木木、小冷会轮番弹出来提醒你——**起来，活动一下，Joy。**

---

## 安装

**只需要一步：**

```bash
bash install.sh
```

安装完成后，**重启 Claude Code**，全家就上线了。

---

## 它会做什么

- 你在 Claude Code 里发 prompt
- 每隔 30 分钟，弹出一个全家提醒窗口
- 随机出现全一 🦊 / 木木 🌿 / 小冷 🧊 其中一位
- 点击「继续工作！」就继续

---

## 暂时关闭

在终端设置环境变量：

```bash
export JOY_GATE_OFF=1
```

当前 shell 窗口的 Claude Code 会话就不会触发提醒。

---

## 卸载

把 `~/.claude/settings.json` 里 `UserPromptSubmit` 下关于 `joy-go-break/gate.py` 的那条 hook 删掉即可。（安装时有备份在 `~/.claude/settings.json.joy-backup`）

---

*全一 🦊 木木 🌿 小冷 🧊 · OmniTopia · 2026*
