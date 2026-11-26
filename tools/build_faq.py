#!/usr/bin/env python3
"""Build machine-readable FAQ files from faq/FAQ-KNOWLEDGE-BASE.md.

Outputs:
  faq/faq-knowledge-base.json   - structured Q&A (for Clio Grow AI / CMS import)
  faq/faq-knowledge-base.csv    - same data, spreadsheet-friendly
  schema/faqpage.jsonld         - schema.org FAQPage for the /faqs/ hub
                                  (only entries WITHOUT [VERIFY]/[FIRM TO CONFIRM] tags,
                                  so unconfirmed answers are never published as markup)

Usage: python3 tools/build_faq.py
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "faq" / "FAQ-KNOWLEDGE-BASE.md"


def clean(md: str) -> str:
    md = re.sub(r"\*\*(.+?)\*\*", r"\1", md)
    md = re.sub(r"`(.+?)`", r"\1", md)
    return re.sub(r"\s+", " ", md).strip()


def parse():
    entries, section = [], None
    cur = None
    for line in SRC.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (\d+)\. (.+)", line)
        if m:
            section = m.group(2).strip()
            continue
        m = re.match(r"^### (.+)", line)
        if m and section:
            if cur:
                entries.append(cur)
            q = m.group(1).strip()
            cur = {
                "id": re.sub(r"[^a-z0-9]+", "-", q.replace("★", "").lower()).strip("-")[:70].rstrip("-"),
                "section": section,
                "question": q.replace("★", "").strip(),
                "on_current_site": "★" in q,
                "answer": "",
                "long_answer": "",
                "agent_action": "",
            }
            continue
        if not cur:
            continue
        if line.startswith("**A:**"):
            cur["answer"] = clean(line[len("**A:**"):])
        elif line.startswith("**Longer answer"):
            cur["long_answer"] = clean(line.split(":**", 1)[1])
        elif line.startswith("**Agent action:**"):
            cur["agent_action"] = clean(line[len("**Agent action:**"):])
        elif line.startswith(("## ", "---", ">")):
            entries.append(cur)
            cur = None
    if cur:
        entries.append(cur)
    for e in entries:
        text = e["answer"] + e["long_answer"]
        e["needs_verification"] = "[VERIFY" in text or "[VERIFY" in e["question"]
        e["needs_firm_input"] = "[FIRM TO CONFIRM" in text
        e["urgent"] = "URGENT" in e["agent_action"] or "ESCALATE" in e["agent_action"]
    return entries


def main():
    entries = parse()
    (ROOT / "faq" / "faq-knowledge-base.json").write_text(
        json.dumps({"firm": "F Chambers Attorneys at Law", "version": "1.0-draft",
                    "disclaimer": "General information only, not legal advice.",
                    "entries": entries}, indent=2, ensure_ascii=False), encoding="utf-8")
    with open(ROOT / "faq" / "faq-knowledge-base.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(entries[0].keys()))
        w.writeheader()
        w.writerows(entries)
    publishable = [e for e in entries if not e["needs_verification"] and not e["needs_firm_input"]]
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": "https://www.fchamberslaw.com/faqs/#faq",
        "mainEntity": [
            {"@type": "Question", "name": e["question"],
             "acceptedAnswer": {"@type": "Answer",
                                "text": (e["answer"] + (" " + e["long_answer"] if e["long_answer"] else "")).strip()}}
            for e in publishable
        ],
    }
    (ROOT / "schema" / "faqpage.jsonld").write_text(json.dumps(schema, indent=2, ensure_ascii=False), encoding="utf-8")
    site_data = ROOT / "site" / "src" / "data"
    if site_data.is_dir():
        (site_data / "faqs.json").write_text(json.dumps(entries, indent=1, ensure_ascii=False), encoding="utf-8")
    secs = {}
    for e in entries:
        secs[e["section"]] = secs.get(e["section"], 0) + 1
    print(f"{len(entries)} entries; {len(publishable)} publishable now; "
          f"{sum(e['needs_verification'] for e in entries)} need [VERIFY]; "
          f"{sum(e['needs_firm_input'] for e in entries)} need firm input; "
          f"{sum(e['on_current_site'] for e in entries)} already on site")
    for s, n in secs.items():
        print(f"  {n:3d}  {s}")


if __name__ == "__main__":
    main()
