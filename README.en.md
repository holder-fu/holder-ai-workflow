# Holder: AI Software Engineering Workflow

`holder` is a portable software-engineering skill for different LLMs and coding agents. It helps an agent understand a real repository, follow local rules, control change scope, track development state, and validate work according to risk.

## Features

- Automatically reads applicable `AGENTS.md`, project maps, and project state files.
- Routes implementation, debugging, refactoring, performance, review, and release tasks by risk.
- Uses `PROJECT_MAP.md`, `MODULE_MAP.md`, and `PROJECT_STATE.md` to avoid wasteful full-repository reading.
- Records the development version, unreleased changes, verification results, and remaining risks.
- Separates version tracking from backups; it does not create ZIP files, snapshots, branches, commits, or tags without explicit authorization.
- Prefers `.cmd` package-manager entry points on Windows to avoid PowerShell execution-policy failures.
- Provides workflows for screenshots, design references, screen recordings, and dynamic visual feedback.

## Install in Codex

```powershell
Copy-Item -Recurse -Force .\holder "$env:USERPROFILE\.codex\skills\holder"
```

Or clone this repository and copy the skill:

```powershell
git clone https://github.com/<your-name>/holder.git
Copy-Item -Recurse -Force .\holder "$env:USERPROFILE\.codex\skills\holder"
```

Refresh or restart Codex. The skill name is `holder`.

## Enable automatic project workflow

Place an `AGENTS.md` file at the project root. Start from `assets/AGENTS.md.template` and fill in the package manager, install/test/build commands, version source, and protected paths. With an applicable `AGENTS.md`, a coding agent should use holder automatically; users do not need to type `$holder` for every task.

Recommended project structure:

```text
project/
├── AGENTS.md
├── PROJECT_MAP.md
├── PROJECT_STATE.md
└── src/
```

## Visual feedback rules

- PNG screenshots are best for layout, colors, text, spacing, and fixed states.
- MP4 recordings are best for dragging, animation, hover, scrolling, latency, action order, and pre-crash behavior.
- After three unsuccessful screenshot iterations, recommend a recording; by the fifth, stop guessing from screenshots alone.
- If the host cannot read a video, state the limitation and request keyframes, timestamps, or equivalent readable evidence.

## Safety boundary

`holder` provides an AI coding workflow only. It does not contain or install screenshot/recording software. Screenshots and recordings are user-provided evidence. It does not publish, push, delete files, or modify external systems without authorization.
