---
title: aiplam
description: >-
  aiplam links the skills, subagents, commands and rules of AI playbooks, shared by organizations and teams, into the
  folders where coding agents read them, without copying them.
---

# aiplam: AI Playbook Manager

Coding agents (Claude Code, GitHub Copilot, Cursor, Codex, Gemini CLI...) read skills, subagents, commands and rules
from folders such as `.claude/skills`, `.agents/skills` or `.github/agents`. Organizations and teams share such
artifacts in **AI playbooks**: common sets needed in many different project repositories, or modules in large
projects.
{.lead}

aiplam manages those playbooks: developers keep a git clone or copy of each playbook, and aiplam links its artifacts
into the folders where agents read them (in the home folder, in each project or in a monorepo), without copying them.
Updating a playbook or switching between different clients or areas of work is one command.
{.lead}

[Install](#install) [Try it in a minute](#try-it-in-a-minute) [Cookbook](docs/cookbook/README.md)
{.actions}

```mermaid
---
config:
  flowchart:
    wrappingWidth: 320
---
flowchart TB
    claude(["Claude Code"]) -- reads its skills and subagents --> managed
    managed["<b>managed folder</b> <i>(here, the home folder, <code>~</code>)</i><br><code>~/.aiplam/</code>: <i>aiplam's configuration</i><br><code>~/.claude/skills/acme-deploy</code><br><code>~/.claude/skills/acme-review</code><br><code>~/.claude/agents/acme-reviewer.md</code>"]
    managed -- links made by aiplam --> playbook
    playbook["<b>playbook folder</b><br><code>~/Workspace/acme-ai-playbook</code><br><i>(a git clone, checked out at tag <code>v1.2.0</code>)</i><br><code>skills/acme-deploy/</code><br><code>skills/acme-review/</code><br><code>subagents/acme-reviewer.md</code>"]
```

## Why aiplam

- **Links, not copies.** Each developer keeps one clone of each playbook, at the tag they choose. aiplam links its
  artifacts where agents read them, so updating is switching the clone to another tag and running `aiplam update`.
- **Several playbooks / agents.** A company playbook, a team playbook and your own, side by side, for Claude
  Code, Copilot, Codex and more; profiles switch between scopes, such as clients or areas of a monorepo.
- **Clean by design.** aiplam only makes and removes links, and the folders that hold them. It never touches what it
  did not make, never runs git commands that change anything, and links all or nothing.
{.cards}

## Install

**macOS and Linux**, with [Homebrew](https://brew.sh):

```bash
brew install arxila/tap/aiplam
```

**Windows**, in PowerShell (no administrator rights needed):

```powershell
irm https://github.com/arxila/aiplam/releases/latest/download/aiplam-install.ps1 | iex
```

[Install](docs/install.md) has the other ways to install aiplam, upgrading, and what Windows needs to link files.

## Try it in a minute

With the example playbooks of aiplam's repository, in a folder that works as a project (everything stays in
`~/aiplam-try`; remove it when done):

```bash
# aiplam's repository, for its example playbooks, and a project folder
git clone --depth 1 https://github.com/arxila/aiplam ~/aiplam-try/aiplam
mkdir ~/aiplam-try/project
cd ~/aiplam-try/project

# make this folder a managed folder, for Claude Code
aiplam init . --agent claude

# add an example playbook: its skills, command and rule, linked into .claude
aiplam add aiplam-lettuce ../aiplam/testdata/playbooks/aiplam-lettuce-playbook
aiplam list
# anything that needs attention
aiplam status

# remove it: its links are removed, and the empty folders
aiplam remove aiplam-lettuce
```

## Read on

- **[Quick start](docs/quick-start.md)** With a real playbook, for every session of Claude Code.
- **[Cookbook](docs/cookbook/README.md)** Recipes for real situations: [a company and a team
  playbook](docs/cookbook/company-and-team.md), [updating playbooks](docs/cookbook/updating-playbooks.md), [switching
  between clients](docs/cookbook/switching-clients.md), [and more](docs/cookbook/README.md).
- **[Concepts](docs/concepts.md)** Playbooks, target folders, profiles and managed folders.
- **[Reference](docs/reference/README.md)** Every command and option, the configuration files, exit codes.
{.cards}
