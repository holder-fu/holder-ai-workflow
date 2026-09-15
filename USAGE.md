# Holder Usage Guide

`holder` is a software-engineering workflow skill for AI coding agents. It helps an agent understand an existing repository, respect project-specific rules, keep changes focused, select validation that matches the risk, and finish release work without silently publishing, deleting, or backing up user data.

This guide explains how to install, invoke, and integrate the skill. The authoritative agent instructions remain in [`SKILL.md`](SKILL.md).

## 1. Requirements

- An AI coding host that supports folder-based skills with a `SKILL.md` entry point.
- Permission for the agent to read the target repository and, for implementation tasks, write the requested files.
- The repository's normal development tools, such as its package manager, compiler, test runner, or build system.

`holder` does not install project dependencies, screen-recording software, or external services by itself. It adapts to the tools already available in the host and repository.

## 2. Installation

### Codex on Windows

Copy the complete `holder` directory into your Codex skills directory:

```powershell
Copy-Item -Recurse -Force .\holder "$env:USERPROFILE\.codex\skills\holder"
```

### Codex on macOS or Linux

```bash
cp -R ./holder ~/.codex/skills/holder
```

Keep the directory name as `holder` and preserve its internal structure. Restart or refresh the coding host after installation if the skill does not appear immediately.

The minimum required file is `holder/SKILL.md`. The bundled `references`, `assets`, `scripts`, and `agents` directories provide the complete workflow and should normally be installed with it.

## 3. Basic Use

You can invoke the skill explicitly:

```text
$holder diagnose why image imports fail in this repository.
```

```text
$holder add keyboard shortcuts for collapsing and expanding selected nodes, then test them.
```

```text
$holder prepare the current version for release, but do not commit, tag, push, or publish it.
```

When a repository's `AGENTS.md` requires the `holder` workflow, the agent should apply it automatically to non-trivial software-engineering tasks. Users do not need to repeat `$holder` in every request.

Be explicit about the desired outcome. Words such as “review,” “diagnose,” “fix,” “implement,” “prepare for release,” and “publish” grant different scopes. A request to inspect or diagnose does not authorize code changes, and a request to prepare a release does not automatically authorize a commit, push, tag, deployment, or publication.

## 4. Recommended Repository Integration

Add an `AGENTS.md` file at the repository root. Start from [`assets/AGENTS.md.template`](assets/AGENTS.md.template) and record only stable project rules, for example:

- package manager and approved commands;
- version source;
- source, generated, and protected directories;
- required tests and builds;
- platform-specific constraints;
- operations that require explicit approval.

A useful layout is:

```text
project/
|-- AGENTS.md
|-- .holder/
|   |-- PROJECT_MAP.md
|   |-- PROJECT_STATE.md
|   `-- modules/
`-- src/
```

The files under `.holder/` are project records, not another implementation layer:

- `PROJECT_MAP.md` routes the agent to important modules and contracts without forcing a full-repository scan.
- `modules/*.md` describes a large subsystem only when a separate module map is useful.
- `PROJECT_STATE.md` records the canonical version source, current target, verified evidence, remaining risks, and next safe step.

Templates are provided in the [`assets`](assets) directory. Existing equivalent project documentation should be reused instead of duplicated.

## 5. How the Workflow Behaves

### Answers, reviews, and diagnosis

For read-only requests, `holder` gathers evidence and reports conclusions without modifying the repository. A diagnosis explains the root cause; it does not silently implement a fix unless the user also requested one.

### Changes and bug fixes

For implementation requests, the agent first checks whether the requested behavior already exists, conflicts with current architecture, or duplicates another feature. It then makes the smallest complete change that satisfies the request and validates the affected behavior.

### Larger projects

For an explicit end-to-end project or version goal, `holder` uses a continuous completion workflow. It records a completion contract, implements the next safe stage, validates it, checks what remains, and continues until acceptance passes or a real blocker requires the user.

### Risk levels

- Low risk: a local, reversible change with a clear impact surface. Use focused inspection and targeted validation.
- Medium risk: shared behavior, multiple modules, or an internal contract. Inspect adjacent implementations and run broader affected tests.
- High risk: public APIs, authentication, permissions, schemas, migrations, production data, destructive operations, or difficult rollback. Establish recovery and validation boundaries before mutation and obtain any required approval.

File count alone does not determine risk.

## 6. Validation

`holder` reuses the repository's own commands whenever possible. Depending on the project and change, validation may include:

- focused unit or contract tests;
- formatting and lint checks;
- type checking;
- an isolated or production build;
- browser or visual acceptance for UI changes;
- dependency, secret, license, and release-artifact checks.

Repository-wide builds, full test suites, and packaging are kept serial to avoid duplicate load and conflicting outputs. Passing one targeted test is not presented as full-project verification. Any skipped or unavailable check is reported as a limitation.

## 7. Release Preparation

Ask for a release-readiness audit when a version is approaching publication:

```text
$holder audit version 2.4.0 for release readiness. Report blockers first. Do not delete, commit, tag, push, or publish anything.
```

The audit separates:

- release blockers;
- recommended cleanup;
- optional improvements;
- intentionally retained files;
- items that could not be verified.

The checked scope covers applicable dependency and supply-chain risks, accidental secrets, debug configuration, unused files, unexpected generated output, package size, build results, and regression evidence. “Ready within checked scope” means the performed checks passed; it is not a guarantee that the software has no defects.

Publication actions remain separate. Authorize them explicitly and name the destination:

```text
Publish the verified holder package to the existing GitHub repository example/holder. Do not create a release tag.
```

## 8. Safety and Authorization Boundaries

`holder` distinguishes ordinary engineering work from consequential actions.

It does not infer permission to:

- delete user files or data;
- create backups, snapshots, archives, branches, commits, or tags;
- push to a remote repository;
- deploy or publish a release;
- change credentials, permissions, or production systems;
- run paid model or generation requests.

When one of these actions is necessary, the agent explains the exact target and obtains the authorization required by the host and project rules. Permission for one action does not imply permission for the others.

Existing uncommitted changes belong to the user unless proven otherwise. The workflow preserves them and avoids destructive Git commands such as `git reset --hard`.

## 9. Practical Prompt Examples

### Diagnose without changing files

```text
$holder inspect why the build fails on Windows. Identify the root cause and affected files, but do not modify anything.
```

### Implement a focused feature

```text
$holder add a unified smart-import detector that distinguishes canvas packages from asset-library packages. Preserve existing import formats and add focused tests.
```

### Review a change

```text
$holder review the current working-tree changes for regressions, security issues, and missing tests. List findings by severity; do not fix them.
```

### Complete a version target

```text
$holder finish the documented 1.8.0 scope end to end. Continue through implementation and final acceptance, stopping only for a real authorization or product-choice blocker.
```

### Prepare, then publish separately

```text
$holder prepare the source package and installation documentation for GitHub. Validate the package, but wait before publishing.
```

After reviewing the result:

```text
Upload that verified package to the existing GitHub repository owner/project and the existing ModelScope repository owner/project. Do not create tags or releases.
```

## 10. Troubleshooting

### The skill is not detected

- Confirm the folder is named `holder`.
- Confirm `holder/SKILL.md` exists and begins with valid YAML frontmatter containing `name: holder` and a `description`.
- Restart or refresh the coding host.
- Check whether the host uses a different skill directory.

### The skill does not activate automatically

- Invoke it explicitly with `$holder`.
- Add a repository `AGENTS.md` that directs non-trivial engineering work to the `holder` workflow.
- Keep `agents/openai.yaml` consistent with the skill and do not disable implicit invocation unless that behavior is intentional.

### The agent reads too much of a large repository

- Add or update `.holder/PROJECT_MAP.md` with verified module entry points.
- Split only genuinely large subsystems into `.holder/modules/*.md`.
- Keep generated output, dependencies, caches, and user data out of the navigation map.

### Validation is too expensive

- Define focused test commands in `AGENTS.md`.
- Use targeted checks during iteration and reserve the necessary broad gate for the final state.
- Do not run builds, full tests, and repository-wide scans concurrently.

### The workflow stops before the whole project is complete

State an explicit end-to-end goal and acceptance conditions. The continuous completion mode applies to a complete project, MVP, release scope, or similar bounded objective; it does not turn every small request into an unlimited project.

## 11. Package Validation

After modifying the skill, run the bundled Codex validator against the `holder` directory:

```bash
python /path/to/skill-creator/scripts/quick_validate.py /path/to/holder
```

The validator checks the folder name, YAML frontmatter, and unfinished scaffold placeholders. Also review that every reference linked from `SKILL.md` exists and that changed scripts run successfully.

## 12. Further Reading

- [`SKILL.md`](SKILL.md): authoritative workflow and routing rules.
- [`README.en.md`](README.en.md): concise English overview.
- [`README.zh-CN.md`](README.zh-CN.md): concise Chinese overview.
- [`references`](references): detailed procedures loaded only for relevant tasks.
- [`assets`](assets): repository-map, project-state, module-map, and `AGENTS.md` templates.
