"""ATS readability check for generated resume / cover-letter PDFs.

Extracts text the way an applicant tracking system (ATS) parser does and
flags anything that commonly breaks first-round screening.

Usage:
  python ats_check.py output/<folder>/resume.pdf [--keywords output/<folder>/keywords.txt]
  python ats_check.py output/<folder>/cover_letter.pdf --type letter

keywords.txt: one JD keyword or phrase per line (lines starting with # are ignored).
Exit code 0 = all checks passed (warnings allowed), 1 = at least one FAIL.
Requires PyMuPDF (`pip install pymupdf`).
"""
import argparse
import re
import sys
import unicodedata

import fitz  # PyMuPDF

MONTHS_FULL = "January|February|March|April|May|June|July|August|September|October|November|December"
REQUIRED_SECTIONS = ["Education", "Skills", "Experience"]
OPTIONAL_SECTIONS = ["Projects", "Publications"]


def normalize(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--type", choices=["resume", "letter"], default="resume")
    ap.add_argument("--keywords", help="file with one JD keyword per line")
    ap.add_argument("--max-pages", type=int, default=1)
    args = ap.parse_args()

    doc = fitz.open(args.pdf)
    text = "".join(page.get_text() for page in doc)
    results = []  # (status, check, detail)

    def add(ok, check, detail="", warn=False):
        results.append(("PASS" if ok else ("WARN" if warn else "FAIL"), check, detail))

    # 1. Page count
    add(doc.page_count <= args.max_pages, "page count", f"{doc.page_count} page(s), max {args.max_pages}")

    # 2. Text is extractable (not an image / outlined text)
    add(len(text.strip()) > (1500 if args.type == "resume" else 800), "text extractable", f"{len(text)} chars extracted")

    # 3. Fonts embedded
    fonts = {f[3]: f for p in doc for f in p.get_fonts()}
    not_embedded = [name for name, f in fonts.items() if f[1] == "n/a"]
    add(not not_embedded, "fonts embedded", ", ".join(not_embedded) or f"{len(fonts)} fonts")

    # 4. Characters that ATS parsers mangle
    pua = sorted({c for c in text if 0xE000 <= ord(c) <= 0xF8FF})
    add(not pua, "no icon / private-use glyphs",
        "found " + " ".join(f"U+{ord(c):04X}" for c in pua) + " (icon fonts such as FontAwesome)" if pua else "")
    lig = sorted({c for c in text if 0xFB00 <= ord(c) <= 0xFB06})
    if lig:
        words = sorted({m.group() for m in re.finditer(r"\w*[ﬀ-ﬆ]\w*", text)})
        add(False, "no ligature glyphs",
            "words extracted with ligatures (keyword search misses them): "
            + ", ".join(unicodedata.normalize("NFKC", w) for w in words[:8]))
    else:
        add(True, "no ligature glyphs")
    add("�" not in text, "no replacement characters", "U+FFFD present" if "�" in text else "")
    splits = re.findall(r"[A-Za-z]+-\n[a-z]+", text)
    add(not splits, "no words hyphenated across lines",
        "split words (keyword search misses them): " + ", ".join(s.replace("\n", "") for s in splits[:8])
        if splits else "")

    # 5. Contact details as clean text tokens
    email = re.search(r"(?<![\w.])[\w.+-]+@[\w-]+(\.[\w-]+)+", text)
    add(bool(email), "email readable as text", email.group() if email else "no clean email token")
    if args.type == "resume":
        phone = re.search(r"(?<!\w)\+?\d[\d\s().-]{7,}\d", text)
        add(bool(phone), "phone readable as text", phone.group().strip() if phone else "not found")
        uris = [l.get("uri", "") for p in doc for l in p.get_links() if l.get("uri")]
        for site in ["linkedin.com/", "github.com/"]:
            in_text = site in text.lower()
            linked = [u for u in uris if site in u.lower()]
            add(in_text or bool(linked), f"{site} profile readable",
                "visible in text" if in_text else
                (f"embedded hyperlink {linked[0]}" if linked else "no URL in text or hyperlinks"))

    # 6. Standard section headings
    if args.type == "resume":
        lines = {normalize(l) for l in text.splitlines()}
        missing = [s for s in REQUIRED_SECTIONS if s.lower() not in lines]
        add(not missing, "standard section headings",
            "missing: " + ", ".join(missing) if missing else ", ".join(REQUIRED_SECTIONS))
        extra = [s for s in OPTIONAL_SECTIONS if s.lower() in lines]
        if extra:
            add(True, "optional section headings", ", ".join(extra))

    # 7. Date formats (prefer "Mon YYYY")
    if args.type == "resume":
        day_dates = re.findall(rf"\b\d{{1,2}}\s+(?:{MONTHS_FULL})\s+\d{{4}}\b", text)
        full_months = re.findall(rf"\b(?:{MONTHS_FULL})\s+\d{{4}}\b", text)
        bad = day_dates + [d for d in full_months if not d.startswith("May ")]
        add(not bad, "consistent 'Mon YYYY' dates",
            "found: " + "; ".join(sorted(set(bad))) if bad else "", warn=True)

    # 8. Keyword coverage
    if args.keywords:
        kws = [k.strip() for k in open(args.keywords, encoding="utf-8")
               if k.strip() and not k.lstrip().startswith("#")]
        flat = normalize(text)
        hit = [k for k in kws if normalize(k) in flat]
        miss = [k for k in kws if k not in hit]
        pct = 100 * len(hit) / len(kws) if kws else 100
        add(pct >= 70, "JD keyword coverage",
            f"{len(hit)}/{len(kws)} ({pct:.0f}%)" + (f"; missing: {', '.join(miss)}" if miss else ""),
            warn=True)

    width = max(len(r[1]) for r in results)
    for status, check, detail in results:
        print(f"[{status}] {check.ljust(width)}  {detail}")
    fails = sum(r[0] == "FAIL" for r in results)
    warns = sum(r[0] == "WARN" for r in results)
    print(f"\n{'ATS CHECK PASSED' if not fails else 'ATS CHECK FAILED'}: {fails} fail(s), {warns} warning(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
