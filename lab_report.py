"""lab_report.py - one page with every experiment's verdict, newest first.

After a night of queue jobs, lab_output/ holds dozens of reports. This collects the
pre-registered verdict from each (introspect, workspace, persona, prompt_myths) into
lab_output/lab_report.md, so you can see in one place what passed and open only those.

  python lab_report.py
"""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent / "lab_output"
STAMP = re.compile(r"_(\d{8})_(\d{6})\.md$")


def verdict_of(name, text):
    lines = text.splitlines()
    if name.startswith("prompt_myths"):
        works = [l.split("|")[1].strip() for l in lines if l.startswith("|") and "**works**" in l]
        acc = next((l for l in lines if l.startswith("Accuracy with no extra sentence")), "")
        base = re.search(r"\*\*([\d.]+%)\*\*", acc)
        head = f"baseline {base.group(1)}; " if base else ""
        return head + ("works: " + "; ".join(works) if works else "no prompt passed the rule")
    if name.startswith("persona_extract"):
        m = next((l for l in lines if l.startswith("Layer chosen")), "")
        return "vector saved; " + re.sub(r"\*\*", "", m).strip() if m else "vector saved"
    if name.startswith("ai_randomness"):
        favs = re.findall(r"behaves like a fair choice among about \*\*([\d.]+)\*\* options out of (\d+)", text)
        orc = re.search(r"oracle predicted \*\*(\d+%)\*\*", text)
        parts = [f"{a} effective choices of {b}" for a, b in favs] + ([f"coin flips predicted {orc.group(1)}"] if orc else [])
        return "; ".join(parts) or "see file"
    if name.startswith("introspect_sample"):
        return "free answers: read or grade them (keyword grades are in the .jsonl)"
    if name.startswith("persona_steer"):
        return "samples to read (no verdict)"
    for l in lines:
        if "verdict" in l.lower() and not l.startswith("|"):
            v = re.sub(r"[*#]", "", l).strip()
            v = re.sub(r"^Verdict[^:]*:\s*", "", v, flags=re.I)
            return v[:220]
    return "(no verdict line found)"


def main():
    rows = []
    for p in OUT.glob("*.md"):
        if p.name == "lab_report.md":
            continue
        m = STAMP.search(p.name)
        when = f"{m.group(1)[:4]}-{m.group(1)[4:6]}-{m.group(1)[6:]} {m.group(2)[:2]}:{m.group(2)[2:4]}" if m else "?"
        text = p.read_text(encoding="utf-8", errors="replace")
        model = re.search(r"[Mm]odel:? `([^`]+)`", text)
        rows.append((when, p.name.split("_2")[0], verdict_of(p.name, text), model.group(1) if model else "", p.name))
    rows.sort(reverse=True)
    passed = [r for r in rows if re.search(r"\bYES\b|works:|Competition: adding|Ignition|introspection signal at", r[2])
              and "No " not in r[2][:3] and "no introspection" not in r[2]]
    md = ["# Lab report", "", f"{len(rows)} reports in lab_output. Check the model column: runs on a test model "
          "don't count.", ""]
    if passed:
        md += ["## Worth opening first", ""] + [f"- {r[0]} **{r[1]}**: {r[2]} ({r[4]})" for r in passed] + [""]
    md += ["## Everything, newest first", "", "| when | experiment | verdict | model | file |", "|---|---|---|---|---|"]
    md += [f"| {w} | {e} | {v.replace('|', '/')} | {mo} | {f} |" for w, e, v, mo, f in rows]
    (OUT / "lab_report.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md[:12 + len(passed)]))
    print(f"\n-> {OUT / 'lab_report.md'}")


if __name__ == "__main__":
    main()
