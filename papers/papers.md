Save the result on skills/publications
# Publication Summary: `[PAPER_TITLE]`

> **Purpose:** This file is a structured publication record designed to be ingested by a resume-generation AI agent. Unlike the repo-summary template (which centers on architecture, deployment, and engineering impact), this template centers on **research problem, methodology, novelty, author contribution, and citation/scholarly impact**. Copy this template for each paper and save it inside your `skills-db/` or `experiences/` folder as `pub-summary-<short-name>.md` READ THE PDF AND USE YOUR VISION NOT JUST TEXT EXTRACTION PDF.

---

## 📋 YAML Frontmatter (machine-readable)

```yaml
---
pub_id: PUB-001
title: ""
authors: []                  # full author list in submission order, e.g. ["Jane Doe", "John Smith", "Me Last"]
author_position: ""          # first | co-first | corresponding | middle | last | senior
my_role: []                  # CRediT roles, e.g. [conceptualization, methodology, software, writing-original-draft]
contribution_level: ""       # lead | equal | supporting
venue: ""                     # journal / conference / workshop name
venue_type: ""                # journal | conference | workshop | symposium | preprint | book-chapter | thesis
publisher: ""                 # e.g., Elsevier, ACM, IEEE, Springer
publication_date: ""
publication_year:
acceptance_rate: null         # e.g., 0.18 (18%) — relevant for selective venues
impact_factor: null           # journal IF at time of publication
quartile: ""                  # Q1 | Q2 | Q3 | Q4
h5_index_venue: null          # Google Scholar h5-index for the venue
doi: ""
arxiv_id: ""
pubmed_id: ""
open_access: false
status: ""                    # published | accepted | in-press | preprint | under-review | submitted
peer_reviewed: true
volume: ""
issue: ""
pages: ""
citations_count: 0            # update periodically (Google Scholar / Semantic Scholar)
altmetric_score: null
awards: []                    # e.g., ["Best Paper Award", "Outstanding Reviewer"]
keywords: []                  # author keywords + indexing terms
primary_skills: []            # skills most heavily demonstrated
secondary_skills: []
domain: ""                    # e.g., NLP, computational biology, robotics, HCI
confidentiality: ""           # public | NDA | anonymized
tags: []                      # flat keyword list for fuzzy matching
---
```

---

## 🧭 Paper Overview (Abstract / TL;DR)

**One-line description:**
> _What this paper contributes in 15–20 words._

**Research problem:**
- _What gap, question, or real-world problem does this work address?_

**Why it matters (motivation):**
- _What was unsolved or suboptimal before this work? Why does the field care?_

**Proposed approach (one paragraph):**
- _Describe the method/model/system at a high level. Avoid jargon where possible._

**Key result / headline finding:**
- _The single most important outcome, quantified._

---

## 🧬 Research Problem & Motivation

**Background:**
- _2–4 sentences situating the work in its field._

**Gap addressed:**
- _What specifically was missing or broken that this paper tackles?_

**Hypotheses / Research questions:**
1. _H1 / RQ1 …_
2. _H2 / RQ2 …_

**Novelty / Contribution statement (3–5 bullets):**
- _What is new vs. prior work (cite nearest neighbors if helpful)._
- _New method? New dataset? New theoretical result? New empirical evidence? Scale-up? Replication?_

---

## 🔬 Methodology & Approach

**Study design:**
- _e.g., controlled experiment, observational study, simulation, RCT, case study, theoretical proof, benchmark study._

**Data / Subjects:**
- _Source, size, demographics, time range, ethics/IRB status._

**Methods / Techniques:**
- _Algorithms, models, statistical tests, ablations._

**Evaluation / Validation:**
- _Metrics used, baselines compared, cross-validation setup, statistical significance tests._

**Reproducibility:**
- _Code released? Data released? Pre-registered? Hyperparameters documented?_

---

## 📊 Key Findings & Results (quantified)

> Lead with numbers. These are the strongest resume-material bullets.

| Metric | Baseline / Prior SOTA | This Work | Improvement |
|--------|----------------------|----------|-------------|
| _e.g., Accuracy_ | 84.1% | 91.3% | +7.2 pp |
| _e.g., F1_ | 0.79 | 0.88 | +11.4% |
| _e.g., Latency_ | 320 ms | 95 ms | −70% |
| _e.g., Sample size_ | — | 12,400 patients | — |

**Qualitative findings:**
- _Key qualitative insights, unexpected results, limitations surfaced._

**Statistical significance:**
- _p-values, confidence intervals, effect sizes where relevant._

---

## 🤝 My Role & Contributions (CRediT roles)

> Use the [CRediT taxonomy](https://credit.niso.org/) — the standard 14 contributor roles — and mark degree (lead / equal / supporting). This is what hiring committees and AI agents map against JD phrasing like "led", "designed", "analyzed", "wrote".

| CRediT Role | Degree | What I Specifically Did |
|-------------|--------|------------------------|
| Conceptualization | lead / equal / supporting | _…_ |
| Methodology | _ | _…_ |
| Software | _ | _…_ |
| Validation | _ | _…_ |
| Formal Analysis | _ | _…_ |
| Investigation | _ | _…_ |
| Resources | _ | _…_ |
| Data Curation | _ | _…_ |
| Writing – Original Draft | _ | _…_ |
| Writing – Review & Editing | _ | _…_ |
| Visualization | _ | _…_ |
| Supervision | _ | _…_ |
| Project Administration | _ | _…_ |
| Funding Acquisition | _ | _…_ |

**Collaboration notes:**
- _Co-authors and institutions, my position in the team, who I mentored or was mentored by._

**Lab / affiliation:**
- _Lab name, PI, university/institute, city, country._

---

## 🛠️ Datasets, Tools & Frameworks Used

**Datasets:**
- _e.g., MIMIC-III, ImageNet, proprietary clinical dataset (N=12,400)._

**Languages:**
- _e.g., Python, R, Julia, MATLAB, C++._

**Libraries / Frameworks:**
- _e.g., PyTorch, scikit-learn, Hugging Face Transformers, StatsModels, SPSS._

**Compute / Infrastructure:**
- _e.g., SLURM cluster, AWS EC2 p4d, Google Cloud TPU v4, local GPU lab._

**Specialized tools:**
- _Lab equipment, simulation software, EHR systems, survey platforms, qualitative-coding tools._

**Statistical / analytical methods:**
- _e.g., mixed-effects models, survival analysis, Bayesian inference, ablation studies._

---

## 🎯 Skills Demonstrated (categorized for skill matching)

**Research design:**
- _experimental design, hypothesis formulation, study design, literature review_

**Quantitative analysis:**
- _statistics, ML modeling, A/B testing, causal inference, benchmarking_

**Technical / engineering:**
- _model training, data pipelines, distributed computing, reproducibility tooling_

**Domain expertise:**
- _clinical informatics, NLP, computer vision, behavioral science, etc._

**Communication:**
- _academic writing, peer review response, conference talks, poster presentations_

**Leadership / collaboration:**
- _multi-institution coordination, mentoring junior researchers, PI interactions_

---

## 📈 Impact & Metrics

| Indicator | Value | Source / Date |
|-----------|-------|---------------|
| Citations | 0 | Google Scholar, YYYY-MM |
| Reads / downloads | 0 | publisher / arXiv |
| Altmetric score | 0 | altmetric.com |
| Press coverage | _ | _ |
| Policy / industry adoption | _ | _ |
| Follow-up grants | _ | _ |
| Invited talks derived | _ | _ |

**Qualitative impact:**
- _Best paper, highlight, cover article, editor's choice._
- _Cited in guidelines, used in production, inspired follow-up work._

---

## 🪄 Resume-Ready Bullet Points (modular, ATS-friendly)

> Pre-written bullets the AI agent can adapt, mix, or trim per JD. Each labeled by focus area so the agent can pick the most relevant. Written in **Action – Problem/Project – Result** format.

**Research / Authorship:**
- "First-authored peer-reviewed publication in `[venue]` (IF `[X]`, acceptance rate `[Y]%`), presenting `[novelty]`."
- "Co-authored `[N]`-author study published in `[journal]`; led `[specific contribution]` across `[N]` institutions."

**Methodology / Design:**
- "Designed `[method/study]` to address `[gap]`, achieving `[metric]` over prior baselines."
- "Developed and validated `[model/framework]` on `[dataset size]`, improving `[metric]` by `[X]%` (p<`[value]`)."

**Analysis / Quantitative:**
- "Performed `[statistical/ML analysis]` on `[N]` samples, surfacing `[finding]` with `[effect size]`."
- "Benchmarked `[N]` methods across `[N]` datasets, establishing new SOTA of `[metric]`."

**Engineering / Implementation:**
- "Built reproducible pipeline in `[stack]` processing `[N]` records; released open-source code (`[N]` GitHub stars)."
- "Engineered `[system]` reducing experiment runtime from `[X]` to `[Y]` on `[cluster]`."

**Impact / Recognition:**
- "Cited `[N]` times since `[year]`; recognized with `[award]`."
- "Work adopted by `[organization/guideline]`, influencing `[decision/policy]`."

**Communication / Talks:**
- "Presented at `[conference]` to `[audience size]`; delivered `[N]` invited talks on this work."

**Leadership / Collaboration:**
- "Coordinated `[N]`-institution collaboration; mentored `[N]` junior researchers on `[topic]`."
- "Secured `[grant amount]` funding as co-PI / contributor."

---

## 🔑 Keyword Bank (for ATS / JD matching)

> Flat list of terms an ATS or JD parser might look for. Include broad and specific variants.

```
peer-reviewed, first-author, corresponding-author, journal-publication,
conference-paper, preprint, impact-factor, citations, h-index,
research-design, methodology, statistical-analysis, machine-learning,
deep-learning, nlp, computer-vision, causal-inference, mixed-effects,
survival-analysis, ablation, reproducibility, open-science, open-data,
irb, human-subjects, clinical-research, benchmarking, state-of-the-art,
grant-writing, peer-review, mentoring, cross-functional, writing,
data-visualization, literature-review, hypothesis-testing
```

---

## 🧠 Lessons Learned & Growth Areas

- _Research insight:_
- _Methodological insight:_
- _Collaboration insight:_
- _What I'd do differently next time:_

---

## 🔗 Artifacts (links to evidence)

- DOI: `[url]`
- ArXiv preprint: `[url]`
- PubMed: `[url]`
- Code / data: `[url]`
- Supplementary materials: `[url]`
- Conference slides: `[url]`
- Poster: `[url]`
- Talk video: `[url]`
- Press / media coverage: `[url]`
- Google Scholar profile entry: `[url]`

---

## ✏️ Notes for the Resume AI Agent

- **Priority signals:** If JD mentions `research`, `publication`, `peer-reviewed`, or `data analysis`, surface this record and prioritize `Research / Authorship` + `Methodology` bullets.
- **Seniority calibration:** For industry R&D roles, emphasize `Engineering / Implementation` + `Impact`; for academic / research-scientist roles, emphasize `Research / Authorship` + `Methodology` + `Impact / Recognition`.
- **Quantify whenever possible** — if a metric is missing, prefer qualitative impact over fabricated numbers.
- **CRediT mapping:** `Conceptualization` + `Methodology` + `Writing – Original Draft` → "led/designed/authored"; `Software` + `Validation` → "engineered/validated"; `Formal Analysis` → "analyzed"; `Supervision` + `Project Administration` → "led/coordinated".
- **Author position matters:** `first` / `corresponding` / `senior` should be foregrounded; `middle` contributions should be framed around the specific CRediT roles held.
- **Avoid** revealing NDA'd collaborators or unpublished peer-review content; anonymize where needed.
- **Combinable with:** other `pub-summary-*.md` files in this database, and with `repo-summary-*.md` files (e.g., the code accompanying this paper).

---

### 📌 Usage Notes (for you, the human)

1. Save one copy per paper as `pub-summary-<short-name>.md`.
2. Fill **YAML frontmatter** fully — that is what the AI agent indexes and filters on first.
3. Use the **CRediT table** honestly; hiring committees (and reviewers) increasingly expect this taxonomy, and it gives the agent precise verbs to map against JDs.
4. Update **Citations / Altmetric** every 6–12 months so impact stays current.
5. Keep the **Bullet Points** section growing as new metrics (citations, adoptions, talks) accrue.
6. The AI agent should treat each file as a "publication record" entity keyed by `pub_id`, linkable to a companion `repo-summary-*.md` when code accompanies the paper.

---

*Template version: 1.0 — designed for personal skills/experience database, academic publications variant.*