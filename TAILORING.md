# Resume Tailoring Guide (for AI agents)

Use this guide when the user pastes a job description (JD) and asks for a resume that fits it.
The goal is a truthful, one-page resume **and a matching cover letter** aimed at that JD. Build
them from the master resume (`main.tex`), the cover-letter template (`cover_letter_template.tex`),
and the local skills database (`skills/`) and input inside (`input.md`).

**All outputs go in `output/<YYYY-MM-DD>-<company>-<role>/`:**

```text
output/2026-10-01-acme-ml-engineer/
  jd.md                # the pasted JD, verbatim
  keywords.txt         # JD keywords, one per line (input to ats_check.py)
  resume.tex           # duplicated from main.tex, then ATS-patched and tailored
  resume.pdf
  cover_letter.tex     # duplicated from cover_letter_template.tex, then written
  cover_letter.pdf
  notes.md             # tailoring report (keyword coverage, gaps, changes)
```

---

## 0. Hard Rules (read first, never break)

1. **NEVER modify `main.tex` (or `main_zh_tw.tex`) directly.** They are the master copies.
   Always **duplicate first**, then edit only the duplicate:
   ```bash
   mkdir -p "output/<YYYY-MM-DD>-<company>-<role>"
   cp main.tex "output/<YYYY-MM-DD>-<company>-<role>/resume.tex"
   cp cover_letter_template.tex "output/<YYYY-MM-DD>-<company>-<role>/cover_letter.tex"
   ```
   The same rule applies to `cover_letter_template.tex`: never edit the template itself.
   Before you finish, confirm the master is unchanged. Run `git diff --stat -- main.tex` and check
   it shows nothing you introduced; the user may have their own uncommitted edits there, which you
   must not revert. If you edited a master file by mistake, tell the user immediately.
2. **No fabrication.** Every claim must come from `main.tex`, a record in `skills/projects/` or
   `skills/publications/`, or something the user said in this conversation. Never invent:
   - metrics, employers, titles, or dates
   - degrees, GPA, or certifications
   - skills with no evidence behind them
3. **Respect each record's `## Notes for the Resume AI Agent`**, especially "Do not claim" lines
   and `risk_note`.
4. **Keep identity facts fixed:**
   - name, contact details (phone, email, location, profile URLs), education entries, GPA.
     The contact row's *format* must change to the ATS-safe version in Step 5a; the facts stay
     the same.
   - employment dates and job titles
   - publication authors, titles, venues, and status

   Only change the order, selection, and wording of content.
5. **One page** unless the user asks otherwise.
6. **Ask before using** a project with `resume_risk: high`. Exception: the JD is explicitly
   security, systems, or reverse-engineering research. The Apex kernel project already in
   `main.tex` is the user's choice. Keep its neutral "introspection/diagnostics" framing, and drop it
   for roles where it adds nothing.
7. **Both PDFs must pass the ATS check** (`python ats_check.py ...`, Steps 6 and 6b) with
   0 FAIL before you report. Don't hand over a resume that an applicant tracking system can't parse.

---

## 1. Inputs

| Source | What it gives you |
|--------|-------------------|
| The pasted JD | Target role, requirements, keywords |
| `main.tex` | Master resume: layout, macros, current wording, fixed facts |
| `skills/index.json` | One entry per project/publication: skills, tags, roles, worthiness, risk, path |
| `skills/INDEX.md` | Human-readable view of the same index |
| `skills/projects/repo-summary-*.md` | Full project records with resume-ready bullets and evidence |
| `skills/publications/pub-summary-*.md` | Paper records (role, methods, results) |
| `gh-clone/fetch.md` §8 | How records are structured and scored |

If `skills/` is missing (it is git-ignored and exists only on the user's machine), tell the user
and tailor from `main.tex` alone.

---

## 2. Workflow

### Step 1 — Save the JD
Write the pasted JD verbatim to `output/<folder>/jd.md`. Use a short kebab-case folder name,
e.g. `2026-10-01-acme-ml-engineer`. If the company or role is unclear, ask, or use `unknown-company`.

### Step 2 — Analyze the JD
Extract and write down (in `notes.md`, see Step 7):
- **Role family:** ml-engineer, ai-engineer, research-assistant, backend, full-stack, data, mobile, etc.
- **Seniority:** intern/junior/mid. The user is a fresh graduate starting an M.Sc. in AI at NYCU
  (Sep 2026), so most fits are intern, junior, or research roles.
- **Must-have skills** vs **nice-to-have skills.**
- **Keywords**, in the JD's exact spelling (e.g. "PyTorch", "LLM fine-tuning", "CI/CD").
- **Domain** (legal-tech, e-commerce, healthcare, ...) and any location, visa, or language needs.

Save the 10–25 most important JD keywords to `output/<folder>/keywords.txt`, one per line, in the
JD's spelling. Put must-haves first and mark nice-to-haves with a `# nice-to-have` comment line
above them. `ats_check.py` uses this file to measure keyword coverage.

### Step 3 — Retrieve matching evidence
1. Load `skills/index.json`.
2. Drop records with `resume_risk: high` (see Hard Rule 6).
3. Score each remaining record:
   - +3 per JD keyword in `primary_skills`
   - +1 per JD keyword in `secondary_skills` or `tags`
   - +2 if `target_roles` matches the role family
   - + `resume_worthiness`
4. Prefer `record_tier: A`, recent `end_date`, and non-coursework when scores are close.
5. Open the top 3–6 project records and all relevant publication records. Read their bullets,
   Impact & Metrics, and Agent Notes.

Match keywords loosely (case-insensitive, and allow synonyms such as `nodejs`/`node.js`,
`llm`/`large language models`, `ml`/`machine learning`).

### Step 4 — Plan the resume
Decide, and note your reasons in `notes.md`:
- **Header tagline** (the italic line under the name): rewrite it to fit the role family in
  ≤ ~14 words. It must still be true. For example, use the current AI-research line for research roles,
  or "Full-stack engineer: TypeScript, Next.js, FastAPI, cloud deployment" for web roles.
- **Section order:**
  - For research/ML roles, put Publications before Experience. That is the current order:
    Education, Skills, Experience, Publications, Projects.
  - For industry SWE roles, use Experience, then Projects, then Publications. Shorten publications if space is tight.
- **Skills section:**
  - Put the JD's must-have skills first in each line.
  - Remove skills that don't matter for this role if space is tight.
  - Add a skill only if a record shows it was really used.
- **Experience:** keep both jobs. Reword bullets to stress the parts the JD cares about. Use only
  facts already in `main.tex`, or in the matching record (e.g. `ECOMMERCE-DEPO79-001` for the
  CV Indo Azka Group internship).
- **Projects:** pick 2–3 that best match the JD and replace weaker ones. Each project gets a heading
  with links (GitHub, plus Live if `live_demo_url` is set) and 1–2 bullets adapted from the record's
  "Resume-Ready Bullet Points".
- **Publications:** keep both for research/ML/AI roles. For unrelated roles, shorten the
  `Contribution:` text rather than deleting the papers; they are a strong signal.

### Step 5a — Keep the duplicate ATS-safe (always)
The master `main.tex` was fixed on 2026-10-01 and passes `ats_check.py` with 0 FAIL. The duplicate
inherits these ATS safeguards, so **keep them and don't reintroduce what they removed:**
- **Ligatures stay off:** the `\defaultfontfeatures{Ligatures={TeX,NoCommon}}` and `\setmainfont{...}`
  lines after `\usepackage{tikz}` stay, so words like "trafficking" don't extract as broken text.
- **Hyphenation stays off:** `\hyphenpenalty=10000` and `\exhyphenpenalty=10000` before
  `\begin{document}` stay. Don't add `\emergencystretch`: it loosens lines and pushed the page
  to 2 pages in testing.
- **Header keeps icons + labels, ATS-safe:** the contact row uses `\resumeIcon{N}` (vector icons
  from `icons/icons.pdf`: 1 phone, 2 email, 3 LinkedIn, 4 GitHub, 5 ORCID, 6 portfolio, 7 location)
  followed by label links: `LinkedIn`, `GitHub`, `ORCID`, `Portfolio`.
  - The icons are outlines, so ATS parsers extract no junk characters from them.
  - The URLs live in the clickable hyperlinks, which ATS read.
  - **Never** use `\fa...` font icons or `\orcidIcon` in visible text: they extract as junk
    characters glued to your contact details.
  - Don't write raw URLs in the header.
  - `\graphicspath` already covers `output/<folder>/`, so the icons resolve from the copy. To rebuild
    or add icons, see the comments in `icons/icons_src.tex`.
- **Dates stay `Mon YYYY`:** e.g. `Sep 2022 -- Apr 2026`. New dates follow the same format.
- **Section headings stay standard** (Education, Skills, Experience, Publications, Projects,
  Certifications...).

If the user gives you an older resume that still has font icons (`\fa...`), apply the same fixes
(compare with the current `main.tex` preamble and header).

**General ATS writing rules** (apply while tailoring):
- Use standard section headings (Education, Skills, Experience, Publications, Projects,
  Certifications). Never rename them to anything clever.
- Spell keywords exactly as the JD does, and give the acronym and the full form at least once
  (e.g. "Retrieval-Augmented Generation (RAG)", "Continuous Integration/Continuous Deployment (CI/CD)").
- Keep it single-column. Put no text in images, headers/footers or text boxes. Use no icons or emoji.
- Put each skill in the Skills section *and* in a bullet where it was used. ATS ranking weights
  keywords in context.

### Step 5b — Tailor the content in the duplicate
Edit only `output/<folder>/resume.tex`.
- **Reuse the existing macros:** `\resumeSubheading`, `\resumeItem`, `\resumeProjectHeading`,
  `\resumePublicationEntry`, and the list start/end macros. Don't rewrite the template or preamble;
  keep the Step 5a ATS safeguards intact.
- **Bullet style:**
  - strong verb + what + how (tech) + result
  - ≤ ~2 lines each, with the JD's terms where they are true
  - mirror the JD's words (e.g. JD says "LLM evaluation", so say "evaluated LLMs" rather than "benchmarked models")
- **Escape LaTeX special characters:** `& % $ # _ { } ~ ^ \` (e.g. `C\#`, `Q\&A`, `100\%`).
- **Quotes and dashes:** use `` ``quotes'' `` and `--` for ranges. Keep the text ASCII.
- **Links:** keep the `\href{...}{\color{blue}GitHub}` pattern for project links.

### Step 6 — Compile and check
Run this inside the tailored folder:
```bash
cd "output/<folder>"
xelatex -interaction=nonstopmode -halt-on-error resume.tex
grep -o "Output written on .*" resume.log     # must say (1 page)
```
- If it spills onto 2 pages, trim in this order:
  1. the weakest project bullet
  2. Interests
  3. coursework items
  4. less relevant skills
  5. shorter publication `Contribution:` text

  Never shrink fonts or margins below the template's values.
- Fix any LaTeX errors. Don't leave overfull boxes that visibly break the layout.
- **Run the ATS check from the repo root.** It must end with `ATS CHECK PASSED` (0 FAIL):
  ```bash
  python ats_check.py "output/<folder>/resume.pdf" --keywords "output/<folder>/keywords.txt"
  ```
  - It checks:
    - page count
    - extractable text and embedded fonts
    - no icon, ligature or replacement characters
    - no words hyphenated across lines
    - email and phone as plain text; LinkedIn and GitHub URLs in text or in the clickable links
    - standard section headings
    - `Mon YYYY` dates
    - JD keyword coverage
  - Fix every FAIL and rerun.
  - Treat a keyword-coverage WARN (< 70%) as a signal. Cover more keywords only where it is true.
    List the genuinely missing ones under Gaps in `notes.md`.
- Delete build artifacts afterwards: `rm -f resume.aux resume.log resume.out resume.xdv`.
  Keep `resume.tex` and `resume.pdf`.

### Step 6b — Write and compile the cover letter
Edit only `output/<folder>/cover_letter.tex` (duplicated from `cover_letter_template.tex`).
- **Fill in the placeholders:** `<DATE>`, `<HIRING MANAGER OR "Hiring Team">`, `<COMPANY>`,
  `<COMPANY LOCATION>`, `<ROLE TITLE>`, and the body paragraphs. Keep the header contact block as
  it is (it matches `main.tex`).
- **Length:** one page, 250–400 words, in 3–4 paragraphs:
  1. **Hook:** the role, why this company/team (use specifics from the JD), and a one-line pitch
     (e.g. "AI M.Sc. student at NYCU with two legal-NLP publications and shipped full-stack work").
  2. **Main evidence:** the 1–2 accomplishments that best fit the JD's must-haves. Use the same
     records as the resume. Give concrete facts (methods, stack, real metrics), never invented ones.
  3. **Second evidence or fit:** another relevant project/experience, teamwork or teaching, and how
     the user would handle a gap from `notes.md` honestly (eagerness to learn X, plus related
     experience with Y). Never claim the missing skill.
  4. **Close:** availability (e.g. M.Sc. at NYCU from Sep 2026, location Hsinchu/Malang, as the JD
     requires), thanks, and a call to action.
- Write in the JD's language and tone. Avoid clichés ("I am writing to express my interest...")
  and avoid repeating resume bullets word for word.
- If the JD gives no hiring-manager name, use "Dear Hiring Team,". Never guess a name.
- Compile it the same way and check it is 1 page:
  ```bash
  xelatex -interaction=nonstopmode -halt-on-error cover_letter.tex
  grep -o "Output written on .*" cover_letter.log     # must say (1 page)
  rm -f cover_letter.aux cover_letter.log cover_letter.out cover_letter.xdv
  ```
- Then, from the repo root, run `python ats_check.py "output/<folder>/cover_letter.pdf" --type letter`.
  It must pass. The template is already ATS-safe (no icons, no ligatures, no hyphenation), so don't
  add icons or decorative fonts to it.

### Step 7 — Write `notes.md` (tailoring report)
Put it in `output/<folder>/notes.md`:
```markdown
# Tailoring notes — <Company> / <Role> (<date>)

## JD summary
- Role family / seniority / domain
- Must-have: ...
- Nice-to-have: ...

## Keyword coverage
| JD keyword | Covered? | Where in resume | Evidence (record id / main.tex) |

## Gaps (JD asks, resume can't truthfully claim)
- ...  -> suggestion (e.g. "mention in cover letter", "learn X", "ask user if they have experience")

## Changes vs main.tex
- Tagline: ...
- Sections reordered: ...
- Projects swapped: removed X, added Y (record id), because ...
- Bullets reworded: ...

## Records used
- PROJECT-ID — why

## ATS check
- resume.pdf: PASSED (0 fail, N warn) — paste the ats_check.py summary lines
- cover_letter.pdf: PASSED
```

### Step 8 — Report to the user
Keep it short. Include:
- the paths to `output/<folder>/resume.pdf` and `output/<folder>/cover_letter.pdf`
- the ATS result for both PDFs (e.g. "ATS check passed: 0 fail, 11/14 JD keywords covered")
- the main changes
- any gaps, plus questions where the user might have experience the database doesn't show

Confirm that `main.tex` and `cover_letter_template.tex` were not modified.

---

## 3. Role Playbooks (starting points, always re-check against the JD)

| Role family | Lead with | Strong records |
|-------------|-----------|----------------|
| AI/ML research, research assistant | Publications, LLM fine-tuning, RAG, evaluation | PUB-001, PUB-002, PUB-003, LEGALLLM-001, SINERGI-001, OPEN-WEBUI-001, NEWS-BIAS-001, PUFFERLIB-001 (RL) |
| ML / AI engineer (industry) | Model training and deployment, APIs, MLOps | DEEPFAKE-001, NEWS-BIAS-001, LEGALLLM-001, OPEN-WEBUI-001, SINERGI-001, WINE-001 |
| Computer vision | CNNs, transfer learning, Grad-CAM, OpenCV | DEEPFAKE-001, MEMEANALIZER-001 |
| NLP / LLM / RAG | RAG pipelines, vector DBs, fine-tuning, eval metrics | PUB-001, PUB-002, LEGALLLM-001, LEGAL-RAG-ASSISTANT-001, OPEN-WEBUI-001, LEGAL-DOCUMENT-ANALYSIS-001 |
| Full-stack / web | Next.js/React/TypeScript, Node/FastAPI, DBs, deployment | NEXTCRM-APP-001, ECOMMERCE-DEPO79-001, BAFAIN-001, ARTIFY-001, JOBSPROUT-001 |
| Backend | FastAPI/Express, auth, DB schema, CI/CD, Docker | BAFAIN-001, ECOMMERCE-DEPO79-001, NEXTCRM-APP-001, ARTIFY-001 |
| Data engineering | Crawlers, ETL, pipelines, document processing | SINERGI-001, MEMEANALIZER-001, NEWS-BIAS-001 |
| Mobile | Flutter, Firebase | ADVENTURABSURD-TRAVEL-APP-001, KOZZZILA-001 |
| Systems / security research | C++, Windows internals, graphics | APEX-EXTERNAL-DRIVER-001 (only with a neutral framing; see Hard Rule 6) |
| Teaching / education roles | Timedoor Academy experience, mentoring | `main.tex` experience entry |

Record IDs can change. Check `skills/index.json` for the current list before using one.

---

## 4. Other Variants

- **Traditional Chinese resume:** only if the user asks. Duplicate `main_zh_tw.tex` the same way
  (to `output/<folder>/resume_zh_tw.tex`), keep its `xeCJK` setup, and apply the same
  content choices. Don't machine-translate technical terms that are usually left in English.
- **No cover letter wanted:** if the user says to skip it, produce only the resume and say so in
  the report. A cover letter is the default.
- **Updating the master:** if the user says a tailored change should become the default, ask
  first. Then apply it to `main.tex` as a separate, explicit step.
