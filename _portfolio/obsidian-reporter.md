---
title: "claude-obsidian-reporter: Git Reports in Obsidian"
excerpt: "Open-source Claude Code skill that turns Git commits into daily, weekly and monthly reports in an Obsidian vault."
collection: portfolio
theme: "Software"
featured: true
order: 4
kind: "Open source"
image: "portfolio/obsidian-reporter.svg"
image_alt: "A graph of report notes grows and rearranges itself: a dashboard, seven projects of different sizes, their weeks and daily notes"
---

![A graph of report notes grows and rearranges itself: a dashboard, seven projects of different sizes, their weeks and daily notes](/images/portfolio/obsidian-reporter.svg)

**What it is for.** Writing down what you did each day takes time, so most developers skip it, and team leads and managers then have to ask. This skill writes that record for you. At the end of the day you run one command in Claude Code: it reads the Git commits of your projects and writes the reports as notes in your Obsidian vault.

**What you get:**

- a daily log for yourself, a weekly summary for the team, a monthly and a yearly report, and one page per project;
- a dashboard with the health of each project and activity charts;
- missed days filled in automatically.

It reads commit messages only, never the source code.

**Install.** Follow the [installation guide](https://github.com/sinaayyy/claude-obsidian-reporter#install). In short:

```bash
git clone https://github.com/sinaayyy/claude-obsidian-reporter.git
cd claude-obsidian-reporter
bash setup-local.sh        # on Windows: double-click install-windows.bat
```

Then open Claude Code in that folder and run `/report-orchestrator discover` to choose your repositories. Obsidian needs a few community plugins, listed in the guide.

![Obsidian graph view: the dashboard linked to a project and its monthly, weekly and daily report notes](/images/portfolio/obsidian-reporter.png)

*The graph view in Obsidian after a few weeks of reports.*

**Stack:** Claude Code skill, Bash, Obsidian (CLI, Dataview, Charts). MIT licence.

[View on GitHub](https://github.com/sinaayyy/claude-obsidian-reporter)
