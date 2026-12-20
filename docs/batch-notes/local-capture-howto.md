# Local capture instructions

These commands are for the user to run on a local computer with Python 3.9 or newer. The queue files contain tab-separated jurisdiction ID, category, and URL rows discovered from captured official pages.

```powershell
python scripts/capture-evidence.py --batch docs/batch-notes/needs-local-capture-batch-03.md
python scripts/capture-evidence.py --batch docs/batch-notes/needs-local-capture-batch-04.md
python scripts/capture-evidence.py --batch docs/batch-notes/needs-local-capture-batch-05.md
git add evidence/raw
git commit -m "Add local captures for batches 03-05"
git push
```

Keep at least two seconds between requests to a site. Follow robots.txt. Stop if the site rate-limits requests. After the evidence is pushed, run ingest-captures.py for affected jurisdictions before evaluating further pack work.

