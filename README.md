# ThinkRook PPT skill

A portable Agent Skill that turns an instructor script into a branded, animated course deck. The same folder works in Claude Code, Codex, Antigravity, Grok, Cursor, and any other agent that reads `SKILL.md`.

The human stays the designer. The agent parses the script, writes a storyboard, waits for approval, builds the deck, and runs the checks.

## What is in this repo

```
thinkrook-ppt-skill/
├── README.md
├── AGENTS.md
├── install.sh
├── install.ps1
├── requirements.txt
├── examples/Section_2.docx
└── skills/thinkrook-ppt/
    ├── SKILL.md
    ├── references/
    ├── scripts/
    └── assets/
        ├── template/ThinkRook_Template.pptx
        ├── reference/Section-2_reference.pptx
        ├── logos/
        ├── icons/
        └── images/
```

`skills/thinkrook-ppt/` is the skill. Everything the agent needs is inside that folder.

## Install on a PC

Requirements: Python 3.10 or newer, and PowerPoint for the final animation check. Install the Dubai font so slides match the brand. LibreOffice and Poppler are optional, for layout previews only.

macOS or Linux:

```bash
git clone <this-repo-url>
cd thinkrook-ppt-skill
./install.sh
```

Windows PowerShell:

```powershell
git clone <this-repo-url>
cd thinkrook-ppt-skill
.\install.ps1
```

The installer adds the Python libraries and copies the skill into the folders these agents read:

| Agent | Personal skill folder |
|---|---|
| Codex, and other tools that read the shared skills folder | `~/.agents/skills/thinkrook-ppt` |
| Claude Code | `~/.claude/skills/thinkrook-ppt` |
| Grok | `~/.grok/skills/thinkrook-ppt` |
| Antigravity | `~/.gemini/config/skills/thinkrook-ppt` |
| Cursor | `~/.cursor/skills/thinkrook-ppt` |

Restart the agent after installing. To update later, `git pull` and run the installer again.

To install into one course folder instead of the whole machine:

```bash
./install.sh --project
```

## Daily use

1. Open the agent in the folder where the script and outputs should live.
2. Ask: `Build lecture 2.1 from examples/Section_2.docx. Use the thinkrook-ppt skill. Stop after the storyboard.`
3. Review `outputs/2.1/storyboard.md`. Reply with edits, or `approved`.
4. The agent builds `outputs/2.1/2.1.pptx`, adds notes and animations, and runs the audit.
5. Open the deck in PowerPoint. Replace placeholders and play every slide once.

## Keep the team consistent

- One person maintains this repo. Everyone else pulls.
- Put real logos in `skills/thinkrook-ppt/assets/logos/` before asking the agent to place them. A missing logo becomes a labeled placeholder.
- When the same hand-fix happens twice, add it to `references/lessons-learned.md` and, if possible, to `scripts/audit_deck.py`.
- This skill uses the LangChain ThinkRook design: Dubai, 13.333 x 7.5 in, and `ThinkRook_Template.pptx`. A course with a different template needs its own skill folder. Do not mix design systems in one skill.

## Limits

- The agent produces a strong draft. Visual polish stays with the designer.
- Animations are entrance builds only. Motion paths, triggers, and morph stay manual.
- LibreOffice previews do not show animations.
