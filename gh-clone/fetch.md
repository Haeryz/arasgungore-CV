# fetch.md — Repo → Project Record Spec (v2.0)

> **Audience:** AI agents that clone a GitHub repository and write a structured project record for the
> owner's personal **skills/experience database**. Downstream resume agents read these records to
> assemble a tailored resume per job description (JD). Every record must be **truthful, evidence-backed,
> and machine-filterable**.

- **Owner:** Muhammad Hariz Faizul Anwar — GitHub `Haeryz` (commit author names may also appear as `Haeryz`, `haeri`, or the owner's full name; check `git shortlog -sne`).
- **Clone location:** `gh-clone/<RepoName>/` (repo root of this CV project).
- **Output location:** `skills/projects/repo-summary-<slug>.md` (`<slug>` = lowercase, hyphenated repo name, e.g. `E-Commerce-depo-79` → `e-commerce-depo79`).
- **Publications** use a separate template: `papers/papers.md` → `skills/publications/pub-summary-<slug>.md`.
- **Index:** after writing records, run `python skills/build_index.py` to regenerate `skills/index.json` and `skills/INDEX.md`.

---

## 1. Agent Workflow (do these in order)

1. **Check for an existing record** in `skills/projects/`. If one exists for this repo, do **not** overwrite it.
   Only add missing frontmatter fields or new facts, and append to `## Evidence / Fetch Notes`.
2. **Clone** (public HTTPS; no credentials needed):
   ```bash
   git clone --filter=blob:none https://github.com/Haeryz/<RepoName>.git gh-clone/<RepoName>
   ```
   `--filter=blob:none` keeps full history but downloads file contents lazily, so large forks and dataset repos stay cheap.
   If the folder already exists, use it as-is or run `git -C gh-clone/<RepoName> pull --ff-only`.
3. **Measure authorship** (this matters most for forks and group projects):
   ```bash
   git -C gh-clone/<RepoName> shortlog -sne --all          # who committed, how much
   git -C gh-clone/<RepoName> log --author=Haeryz --stat    # what the owner actually touched
   git -C gh-clone/<RepoName> log --reverse --format=%ad --date=short | head -1   # start date
   git -C gh-clone/<RepoName> log -1 --format=%ad --date=short                    # last activity
   ```
4. **Inspect the evidence:** README/docs, package manifests (`package.json`, `requirements.txt`,
   `pyproject.toml`, `pubspec.yaml`, `*.csproj`, `*.vcxproj`, `go.mod`, `Dockerfile`), CI configs (`.github/workflows`),
   source tree layout, tests, notebooks (read markdown + output cells for real metrics), deployment config,
   and any live demo URL in the README or repo description.
5. **Pick a tier** (§3), then **write the record** using the template (§5 Tier A or §6 Tier B).
6. **Do not execute** untrusted binaries, drivers, installers, cheats, or scripts that touch networks/accounts.
   Static reading is enough. Do not run `npm install` / `pip install` unless strictly needed to read a fact.
7. **Never modify the cloned repo** (no commits, no pushes, no file edits inside `gh-clone/<RepoName>/`).
8. **Clean up:** once the record is written and verified, delete the clone to save disk space
   (`rm -rf gh-clone/<RepoName>`). Only `gh-clone/fetch.md` should remain. The record's Evidence / Fetch Notes
   (commit SHA + date) is enough to re-clone later.

---

## 2. Evidence Rules (non-negotiable)

- **No fabricated numbers.** Only report metrics found in the repo (README, notebook outputs, logs, reports,
  commit messages, CI badges). Each metric gets a `Source` (file path). If no metric exists, write
  `Not documented in repo` — downstream agents prefer qualitative impact over invented numbers.
- **Separate fact from inference.** Use plain statements for things seen in code. Prefix inferred items with
  `(inferred)`, e.g. "(inferred) Solo project — single committer, no collaborators listed."
- **Forks:** describe **only the owner's commits** (the delta vs upstream). The upstream project's features
  belong in `## Project Overview` as *context*, never in contributions or bullets. Set `is_fork: true`,
  `upstream_repo`, and `own_commits`.
- **Group projects:** credit only what the owner's commits show. Note teammates by GitHub handle/role, never by
  email.
- **Coursework** (Indonesian course names like *Praktikum*, *UAS*, *UTS*, *Tugas*, *Penalaran Komputer*):
  set `context: coursework` and say so honestly. It's still valid resume material for junior/intern roles.
- **Unprofessional repo names:** use a neutral, descriptive `project_name` (e.g. "Flutter Mobile App Prototype")
  and keep the real name only in `repo_name` / `repo_url`. Add a note for the resume agent.
- **Sensitive repos** (game cheats, automation that breaks ToS, scrapers of private data, offensive tooling):
  set `resume_risk: high` and add `risk_note`. Describe the transferable engineering (systems programming,
  memory/graphics, computer vision, automation) without operational misuse instructions, and tell the resume
  agent when **not** to include the project.
- **Secrets:** if you see API keys, tokens, or `.env` values committed in the repo, **do not copy them**.
  Note "credentials appear committed — owner should rotate" in Evidence / Fetch Notes.
- **Dates** are absolute (`YYYY-MM-DD`) from git history, never "recently".

---

## 3. Tiers

| Tier | When | Record |
|------|------|--------|
| **A — full** | Substantive project: real app/model/pipeline/tooling, ≥ ~500 lines of own code, or meaningful research/ML results, or notable fork contributions (e.g. ≥ 5 non-trivial own commits) | Full template §5 |
| **B — compact** | Small, coursework, practice, template-based, unfinished, or ≤ a few own commits on a fork | Compact template §6 |
| **Skip** | Empty repo, readme-only, fork with **zero** own commits, or this CV repo itself | No file; list it in the batch report with the reason |

When in doubt between A and B, choose **B**. Short, accurate records are better than padded ones.

---

## 4. Frontmatter Schema (v2)

The record **starts with real YAML frontmatter** (`---` on line 1, *not* inside a code fence) so it can be
parsed. All keys must be present; use `""`, `[]`, `0`, or `null` when unknown.

```yaml
---
schema_version: 2
record_type: project            # project | publication
record_tier: A                  # A | B
project_id: <SLUG-UPPER>-001    # e.g. E-COMMERCE-DEPO79-001
project_name: ""                # neutral, professional display name
repo_name: ""                   # exact GitHub repo name
repo_url: ""
live_demo_url: ""
project_type: ""                # web-app | api | mobile-app | desktop-app | data-pipeline | ml-model | ml-research | library | cli-tool | game | browser-extension | automation | infra | coursework-exercises | other (combine with " / ")
context: ""                     # personal | coursework | research | freelance | hackathon | open-source-contribution | team-project | work
status: ""                      # active | shipped | prototype | archived | incomplete
start_date: ""                  # YYYY-MM-DD, first commit
end_date: ""                    # YYYY-MM-DD, last commit ("" if active)
duration_months: 0
role: ""                        # e.g. Solo Full-Stack Developer, ML Engineer, Contributor
team_size: 0                    # number of distinct human committers (or documented team)
is_fork: false
upstream_repo: ""               # owner/name when is_fork
own_commits: 0                  # commits authored by the owner
total_commits: 0                # commits on default branch
contribution_share: ""          # e.g. "100%", "~35% of commits", "6 commits on top of upstream"
primary_languages: []           # from source files, e.g. [typescript, python]
domain: ""                      # e.g. e-commerce, legal-ai, computer-vision, devtools, gaming
seniority: ""                   # junior | mid | senior — level the work demonstrates
confidentiality: public         # public | NDA | anonymized
target_roles: []                # roles this best supports, e.g. [ml-engineer, backend-engineer, full-stack-engineer, data-scientist, mobile-developer, game-developer, ai-engineer, research-assistant]
resume_worthiness: 0            # 1–5 (5 = flagship; 1 = only for filler/very junior roles)
resume_risk: none               # none | low | high
risk_note: ""                   # why risky + how to frame/omit
tags: []                        # flat lowercase keywords for fuzzy matching
primary_skills: []              # heaviest-used skills (highest matching weight)
secondary_skills: []
soft_skills: []
impact_keywords: []
related_records: []             # other project_id / pub_id values (e.g. a repo backing a paper)
evidence_level: ""              # verified-in-code | readme-claims | mixed
last_verified: ""               # YYYY-MM-DD you inspected the repo
---
```

**Scoring guide for `resume_worthiness`:**
5 = deployed or research-grade, distinctive, strong evidence · 4 = complete non-trivial project ·
3 = solid but standard (CRUD app, course ML project with results) · 2 = small/partial/template-based ·
1 = tiny exercise or joke repo.

---

## 5. Tier A Template (full record)

Keep the section headings exactly as written (agents parse them). No emoji in headings.

```markdown
---
<frontmatter per §4>
---

## Project Overview

**One-line description:**
> What this project does, in 15–20 words.

**Problem it solves:**
- ...

**Solution / What I built:**
- ...

**Why it matters (business context):**
- Who uses it, scale, outcome. If undocumented, say so instead of guessing.

## Architecture & Technical Decisions

**Architecture summary:**
- 2–4 sentences on system shape (components, data flow, hosting).

**Key architectural decisions:**
| Decision | Chose | Why (evidence or "(inferred)") | Alternatives Considered |
|----------|-------|--------------------------------|-------------------------|

**Notable technical components:**
- `path/to/module` — what it does

## Tech Stack (categorized for skill matching)

**Languages:**
**Frameworks / Libraries:**
**Frontend:**
**Backend:**
**Databases / Caches:**
**Cloud / Infrastructure:**
**DevOps / CI-CD:**
**Observability / Monitoring:**
**Data / ML (if applicable):**
**Testing:**
**Third-party APIs / Integrations:**
**Tools & Workflow:**
(Write "None documented" for empty categories, don't delete them.)

## My Role & Contributions

**Role title:**
**Scope of ownership:**
- ...

**Key contributions (action-oriented, from git history):**
1. ...

**Collaboration:**
- Teammates/upstream maintainers by handle, PR/review workflow, coursework group, etc.

## Impact & Metrics (quantified)

| Metric | Value | Context | Source |
|--------|-------|---------|--------|
| e.g. Test accuracy | 94.1% | EfficientNetV2-S on held-out set | `notebook/train.ipynb` output cell |

**Qualitative impact:**
- Deployment, stars/forks, grades/awards, adoption — only if evidenced.

## Challenges Solved (problem -> approach -> result)

**Challenge 1:**
- _Problem:_ ...
- _Approach:_ ...
- _Result:_ ...

(2–4 challenges, grounded in code/commits.)

## Resume-Ready Bullet Points (modular, ATS-friendly)

> Each bullet: strong verb + what + how (tech) + result. Only real numbers. 1 line each (≤ ~25 words).
> Group by focus area; include only areas this project genuinely supports.

**Architecture / Design:**
- ...
**Product / Feature:**
- ...
**Data / ML:**
- ...
**Performance / Optimization:**
- ...
**DevOps / Reliability:**
- ...
**Leadership / Ownership / Collaboration:**
- ...

**One-line resume entry (for space-constrained resumes):**
- `<Project Name> | <Tech, Tech, Tech>` — single bullet summarizing the project.

## Keyword Bank (for ATS / JD matching)

```
comma, separated, lowercase, keywords, including, synonyms (e.g. "nodejs, node.js, node")
```

## Lessons Learned & Growth Areas

- _Technical insight:_
- _Process insight:_
- _What I'd do differently:_

## Artifacts (links to evidence)

- Repo:
- Live:
- Docs / Wiki:
- Demo video / screenshots:
- Related paper:

## Notes for the Resume AI Agent

- **Priority signals:** If the JD mentions X, lead with bullets from focus area Y.
- **Framing:** how to describe the project honestly (coursework, fork contribution, prototype, etc.).
- **Do not claim:** things the evidence does not support.
- **Pairs well with:** related project_id / pub_id values.

## Evidence / Fetch Notes

- Source cloned from `<repo_url>` into `gh-clone/<RepoName>`; inspected commit `<short-sha>` dated `<YYYY-MM-DD>`.
- Commit history: `<N>` commits from `<start>` to `<end>`; authors: `<handle: count, ...>`.
- File inventory: e.g. "42 `.ts`, 12 `.tsx`, 3 notebooks, Dockerfile, GitHub Actions workflow".
- What was verified vs. taken from README; anything not executed and why.
```

---

## 6. Tier B Template (compact record)

Same frontmatter (§4) with `record_tier: B`. Only these sections:

```markdown
---
<frontmatter per §4>
---

## Project Overview

**One-line description:**
> ...

**What I built:**
- 2–4 bullets.

## Tech Stack (categorized for skill matching)

**Languages:**
**Frameworks / Libraries:**
**Tools & Workflow:**
(add other categories only if relevant)

## Resume-Ready Bullet Points (modular, ATS-friendly)

- 1–3 honest bullets.

**One-line resume entry (for space-constrained resumes):**
- ...

## Keyword Bank (for ATS / JD matching)

```
...
```

## Notes for the Resume AI Agent

- When to include (e.g. "only for junior/intern roles needing Django") and how to frame it.

## Evidence / Fetch Notes

- Clone source, inspected commit + date, commit count/authors, what was verified.
```

---

## 7. Quality Checklist (run before saving)

- [ ] Frontmatter parses as YAML; every §4 key is present; `project_id` is unique in `skills/`.
- [ ] Every number in Impact/Bullets has a source in the repo.
- [ ] Fork records only credit the owner's commits.
- [ ] `resume_risk` and `risk_note` are set for sensitive projects.
- [ ] No secrets, emails, or personal data copied from the repo.
- [ ] Bullets are distinct (not the same bullet reworded) and start with strong verbs (Built, Designed, Trained, Implemented, Automated, Deployed, Reduced...).
- [ ] Keyword Bank includes common synonyms/abbreviations (e.g. `js, javascript`, `ml, machine learning`).
- [ ] Section headings match the template exactly.
- [ ] Clone deleted from `gh-clone/` after the record is saved.

---

## 8. How Resume Agents Should Use This Database

1. Load `skills/index.json` (one entry per record: id, name, tier, roles, skills, tags, worthiness, risk, dates, path).
2. Filter by `resume_risk != high` (unless the JD is explicitly security/game-hacking research), then score
   records by overlap between JD keywords and `primary_skills` (weight 3), `secondary_skills`/`tags` (weight 1),
   `target_roles` (weight 2), plus `resume_worthiness`.
3. Open the top 3–5 record files and pick bullets from the focus areas that match the JD. Adapt wording to the
   JD's terminology without adding unsupported claims.
4. Prefer `record_tier: A` and recent `end_date` when scores are close. Use the one-line entry for space-limited resumes.
5. Combine with `skills/publications/` records for research/ML roles.

---

*Spec version 2.0 (2026-10-01). v1.0 was a fill-in template only; v2 adds the agent workflow, evidence rules,
fork/authorship handling, tiers, extended frontmatter (`schema_version`, `record_tier`, `is_fork`, `own_commits`,
`target_roles`, `resume_worthiness`, `resume_risk`, `related_records`, `evidence_level`, ...), and the index build step.*
