#!/usr/bin/env python3
"""Write stats.json from a private git repo (aggregate numbers only) and commit it here.

Never pushes. Publishes no commit messages, file names or diffs.
Usage: update_stats.py [path-to-source-repo]
"""
import collections, datetime as dt, json, pathlib, subprocess, sys

SITE = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "~/CodingProjects/Volley-Stream").expanduser()
WEEKS = 26
LANGS = {"ts": "TypeScript", "tsx": "TypeScript", "js": "JavaScript", "swift": "Swift", "kt": "Kotlin"}


def git(*args, cwd=SRC):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


days = [dt.date.fromisoformat(d) for d in git("log", "--all", "--format=%ad", "--date=short").split()]
if not days:
    sys.exit("no commits found in " + str(SRC))

monday = lambda d: d - dt.timedelta(days=d.weekday())
this_week = monday(dt.date.today())
per_week = collections.Counter(monday(d) for d in days)
series = [per_week.get(this_week - dt.timedelta(weeks=i), 0) for i in range(WEEKS - 1, -1, -1)]

files = collections.Counter()
for f in git("ls-files").splitlines():
    lang = LANGS.get(f.rsplit(".", 1)[-1]) if "." in f else None
    if lang and not f.startswith(("portable/", "attached_assets/")):
        files[lang] += 1

stats = {
    "commits": len(days),
    "activeDays": len(set(days)),
    "firstCommit": min(days).isoformat(),
    "weeklyCommits": series,
    "weeksShown": WEEKS,
    "languages": [{"name": n, "files": c} for n, c in files.most_common()],
    "updated": dt.date.today().isoformat(),
}
out = SITE / "stats.json"
new = json.dumps(stats, indent=2) + "\n"
if out.exists() and out.read_text() == new:
    print("stats unchanged")
    sys.exit(0)
out.write_text(new)
git("add", "stats.json", cwd=SITE)
git("commit", "-m", "chore: update build stats", cwd=SITE)
print("committed", stats["commits"], "commits;", "push when ready: git push")
