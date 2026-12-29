"""Locate notebook, Python and SQL practice material by module in the original course archive."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
from collections import Counter


def analyze():
    rows=[]
    for folder in sorted((ROOT/'01-Lesson-Plans').iterdir()):
        if not folder.is_dir():
            continue
        counts=Counter(f.suffix.lower() for f in folder.rglob('*') if f.is_file()
                       and not any(s.startswith('.') or s=='__pycache__' for s in f.relative_to(folder).parts))
        values=[counts[s] for s in ('.ipynb','.py','.sql')]
        if sum(values):
            rows.append([folder.name,*values,sum(values)])
    return rows


if __name__ == "__main__":
    from report import publish
    publish(analyze())
