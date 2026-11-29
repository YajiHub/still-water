"""Builds docs/contribution-log-lab5.docx from git history on main (solo project)."""
import subprocess
from pathlib import Path
from ieee import Paper
from docx.enum.text import WD_ALIGN_PARAGRAPH
CENTER = WD_ALIGN_PARAGRAPH.CENTER

HERE = Path(__file__).parent
REPO = HERE.parents[2]
OUT = Path(__import__("os").environ.get("PAPER_OUT_DIR", HERE.parents[1])) / "contribution-log-lab5.docx"
log = subprocess.run(["git", "-C", str(REPO), "log", "HEAD", "--no-merges", "--date=short",
                      "--format=%ad\t%h\t%an\t%s"], capture_output=True, text=True, encoding="utf8").stdout.strip().split("\n")
rows = [["Date", "Commit", "Author name", "What was built or changed"]]
for line in reversed(log):
    d, h, a, s = line.split("\t", 3)
    rows.append([d, h, a, s[:95]])

p = Paper(manuscript=True)
p.in_appendix = True
from ieee import _cols
_cols(p.doc.sections[0], 1)
p.p("**ITSD 85 Lab 5: Individual contribution log**", 14, indent=0, after=8, align=CENTER)
p.p("Student: Jopur Jay Montecillo II. Section: 4C. Team: solo (individual work).", 12, indent=0)
p.p("Repository: https://github.com/YajiHub/still-water — every commit link has the form "
    "https://github.com/YajiHub/still-water/commit/<commit>.", 12, indent=0, after=6)
p.p("All commits below were made by the student, under the GitHub account YajiHub and the student's own Git name. "
    "AI tool use is stated in the Acknowledgment of each lab paper. Merge commits "
    "of pull requests are left out. Main areas built: the Unity client (levels 1–5, level select and saving, "
    "Listener AI, catch camera, touch controls and layout editor, settings, multiplayer client), the Colyseus server "
    "and its tests, the CI/CD pipeline, the original Listener model and music scripts, and the documentation.",
    12, indent=0.5, after=10)
p.table(f"Commits on main ({len(rows) - 1}, oldest first)", rows, widths=[1.0, 0.8, 1.45, 3.0], size=10, keep_together=False)
p.save(OUT)
print("wrote", OUT, len(rows) - 1)
