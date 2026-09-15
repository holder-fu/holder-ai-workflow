# Holder：AI 编程工程工作流

`holder` 是面向不同大模型和编程代理的通用软件工程 skill，帮助 AI 理解真实代码库、遵循仓库规则、控制变更范围、记录版本状态并完成风险匹配的验证。

## 功能

- 自动读取适用的 `AGENTS.md`、项目地图和项目状态。
- 按风险处理修改、调试、重构、性能、审查和发布任务。
- 使用 `.holder/PROJECT_MAP.md`、`.holder/modules/` 下的模块地图和 `.holder/PROJECT_STATE.md`，减少大型项目的无效全文读取。
- 记录版本、未发布变更、验证结果和剩余风险。
- 区分版本记录与备份；未经授权不创建 ZIP、快照、分支、commit 或 tag。
- Windows 下优先使用 `.cmd` 包管理器入口，避免 PowerShell 执行策略问题。
- 提供截图、设计稿、录屏和动态视觉反馈流程。
- 宿主支持时复用原生子智能体能力；只拆分独立任务，避免重叠写入，最终结果由主智能体核验。

## 安装到 Codex

```powershell
Copy-Item -Recurse -Force .\holder "$env:USERPROFILE\.codex\skills\holder"
```

或从 GitHub 克隆后复制：

```powershell
git clone https://github.com/<your-name>/holder.git
Copy-Item -Recurse -Force .\holder "$env:USERPROFILE\.codex\skills\holder"
```

刷新或重启 Codex 后，skill 名称为 `holder`。

## 项目自动接入

在项目根目录放置 `AGENTS.md`，推荐从 `assets/AGENTS.md.template` 复制，并填写包管理器、测试、构建、版本来源和禁区。存在适用的 `AGENTS.md` 后，AI 编程代理应自动使用 holder，用户不需要每次输入 `$holder`。

推荐项目结构：

```text
project/
├── AGENTS.md
├── .holder/
│   ├── PROJECT_MAP.md
│   ├── PROJECT_STATE.md
│   └── modules/
└── src/
```

## 视觉反馈

- PNG 截图适合布局、颜色、文字、间距和固定状态。
- MP4 录屏适合拖动、动画、悬停、滚动、延迟、操作顺序和闪退前过程。
- 截图连续 3 次仍未对齐时建议改用录屏，最迟第 5 次停止仅凭截图猜测。
- 宿主不能读取视频时，应说明限制并请求关键帧、时间戳或等价证据。

## 安全边界

`holder` 只提供 AI 编程工作流，不包含或安装截图/录屏软件。截图和录屏仅作为用户提供的证据素材。未经授权不会自动发布、推送、删除文件或修改外部系统。

## 开源许可

本项目采用 [MIT License](LICENSE) 开源。
