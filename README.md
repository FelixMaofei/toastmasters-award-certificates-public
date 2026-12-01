# 头马电子奖状生成助手（公开通用版）

由 **Super AI Lab 头马俱乐部**会长 Felix（毛斐）开源维护，适用于任意头马（Toastmasters）俱乐部内部例会表彰。

内置官方 Toastmasters International 品牌 Logo、**第 0 步真人照转 Q 版公仔提示词＋一键去白底脚本 (`scripts/remove_bg.py`)**，以及 **3 套可切换视觉风格**：

- **`brand-blue`（默认 · 头马官方品牌蓝）**：严格遵循《Toastmasters Brand Manual (Rev. 09/2025)》Loyal Blue `#004165` ↔ Blissful Blue `#006094` 渐变、True Maroon `#772432` 顶带、Happy Yellow `#F2DF74` 金线与官方 Logo。
- **`brand-maroon`（头马官方酒红典藏）**：遵循品牌手册 Deep Maroon `#3B0104` ↔ Rich Maroon `#781327` 渐变，适合演讲比赛、换届与周年庆。
- **`navy-gold`（深蓝星夜鎏金）**：深蓝星空舞台经典款（Super AI Lab 经典风），同样保留官方 Logo。

## 安装方式

- **WorkBuddy（推荐）**：在 SkillHub 搜索「`头马 Felix`」→ 找到「头马电子奖状助手-Felix」点击一键安装。
- **Claude Code / Codex / OpenClaw**：直接把下面这句话发给你的 AI 助手：

> 请从 https://github.com/FelixMaofei/toastmasters-award-certificates-public 安装仓库根目录的 Skill，名称为 `mingyuan-award-certificates-public`，安装到当前工具支持的 Skills 目录；若已安装同源公开版则更新，并确认安装成功。

## 离线网页版（不装 AI 也能直接用）

直接双击打开本仓库的 `assets/certificate.html`：选入获奖者透明底 PNG、选好视觉风格、填写俱乐部名称、奖项、姓名、颁奖语、期数、主题和日期，即可在本地浏览器直接导出 1920 × 1080 高清奖状 PNG，全程本机处理、无需上传。

## 还没有透明底 Q 版公仔图？

先看 `references/generate-chibi-portrait.md` 的标准提示词用 AI 生成白底 Q 版人物，再运行自带脚本一键去白底：

```bash
python3 scripts/remove_bg.py --input raw-chibi.png --output member-portraits/获奖者昵称.png
```
