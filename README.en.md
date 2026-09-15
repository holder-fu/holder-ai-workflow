# Holder: AI Software Engineering Workflow

`holder` is a portable software-engineering skill for different LLMs and coding agents. It helps an agent understand a real repository, follow local rules, control change scope, track development state, and validate work according to risk.

For installation, invocation, repository integration, release preparation, examples, and troubleshooting, see the complete [English usage guide](USAGE.md).

## Features

- Automatically reads applicable `AGENTS.md`, project maps, and project state files.
- Routes implementation, debugging, refactoring, performance, review, and release tasks by risk.
- Uses `.holder/PROJECT_MAP.md`, module maps under `.holder/modules/`, and `.holder/PROJECT_STATE.md` to avoid wasteful full-repository reading.
- Records the development version, unreleased changes, verification results, and remaining risks.
- Separates version tracking from backups; it does not create ZIP files, snapshots, branches, commits, or tags without explicit authorization.
- Prefers `.cmd` package-manager entry points on Windows to avoid PowerShell execution-policy failures.
- Provides workflows for screenshots, design references, screen recordings, and dynamic visual feedback.
- Reuses native host subagents when available; delegates only independent work, prevents overlapping writes, and keeps final verification with the primary agent.

## Install in Codex

```powershell
Copy-Item -Recurse -Force .\holder "$env:USERPROFILE\.codex\skills\holder"
```

Or clone this repository and copy the skill:

```powershell
git clone https://github.com/holder-fu/holder-ai-workflow.git holder
Copy-Item -Recurse -Force .\holder "$env:USERPROFILE\.codex\skills\holder"
```

Refresh or restart Codex. The skill name is `holder`.

## Enable automatic project workflow

Place an `AGENTS.md` file at the project root. Start from `assets/AGENTS.md.template` and fill in the package manager, install/test/build commands, version source, and protected paths. With an applicable `AGENTS.md`, a coding agent should use holder automatically; users do not need to type `$holder` for every task.

Recommended project structure:

```text
project/
├── AGENTS.md
├── .holder/
│   ├── PROJECT_MAP.md
│   ├── PROJECT_STATE.md
│   └── modules/
└── src/
```

## Visual feedback rules

- PNG screenshots are best for layout, colors, text, spacing, and fixed states.
- MP4 recordings are best for dragging, animation, hover, scrolling, latency, action order, and pre-crash behavior.
- After three unsuccessful screenshot iterations, recommend a recording; by the fifth, stop guessing from screenshots alone.
- If the host cannot read a video, state the limitation and request keyframes, timestamps, or equivalent readable evidence.

## Safety boundary

`holder` provides an AI coding workflow only. It does not contain or install screenshot/recording software. Screenshots and recordings are user-provided evidence. It does not publish, push, delete files, or modify external systems without authorization.

## License

Released under the [MIT License](LICENSE).
