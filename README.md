# Ape Skills

Skills for apes like us, so we can do our jobs better and make our lives easier.

## Installation

Install a skill with `npx skills`.

```bash
npx skills add https://github.com/arpitbbhayani/ape-skills/tree/master/<skill-name>
```

For example, to install `ape-commit`:

```bash
npx skills add https://github.com/arpitbbhayani/ape-skills/tree/master/ape-commit
```

Or you can download the skill directory and copy it into your Claude skills folder:

```bash
cp -r ape-commit ~/.claude/skills/
```

Each subdirectory is a self-contained skill and can be installed individually.

## Usage

Just say `ape ...` and the matching skill takes over. For example, `ape commit` triggers the commit formatting skill.

You can also tag a skill explicitly with `/skill`, e.g. `/ape-commit`.

## Skills

| Skill                                      | Description                                                                |
| ------------------------------------------ | -------------------------------------------------------------------------- |
| [ape-commit](./ape-commit)                 | Formats git commit messages with a crisp summary and imperative bullets.   |
| [ape-style-markdown](./ape-style-markdown)         | Applies consistent, professional Markdown formatting rules to any output.  |
| [ape-cli-terminal-experience](./ape-cli-terminal-experience) | Designs a CLI's terminal experience the Claude Code way -- palette, glyphs, spinners, prompts, listings, and full-screen TUI views. |
| [ape-explain](./ape-explain)               | Writes or explains a substantial document as one self-contained HTML page -- design docs, RFCs and system designs from rough notes; explainers for papers, blogs, specs, codebases and postmortems; walkthrough guides for PRs. Also writes standalone pseudocode. Each point goes in the medium that carries it (figures, prose, tables, code), with sourced facts kept apart from assumptions and TBDs. Requires the `reference/` directory alongside `SKILL.md`. |
| [ape-paper-auditor](./ape-paper-auditor)   | Audits a systems or database research paper as a conference reviewer (VLDB/PVLDB, SIGMOD, ICDE, CIDR) and predicts acceptance with evidence-backed reasons, venue rule checks, novelty search, evaluation/artifact audits, and a ranked fix list. Requires the `reference/` directory alongside `SKILL.md`. |


## License

MIT License. See [LICENSE](./LICENSE).
