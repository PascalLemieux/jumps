"""Rewrite the opening cells of every notebook from ``jumps.series``.

Usage: ``python tools/stamp_headers.py`` from the repo root, or with ``--check``
to list what would change without writing anything.

Every notebook opens with three cells: the title, a code cell that shows the
bio with ``series.say_bio()``, and the pitch with the table of posts. The title
and the pitch are rewritten here. The bio is not: each notebook shows it from
``series.BIO`` when it runs. Outputs are left alone.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from jumps.series import header_markdown, series_markdown  # noqa: E402


def _source(cell: dict) -> str:
    return cell["source"] if isinstance(cell["source"], str) else "".join(cell["source"])


def main() -> None:
    check = "--check" in sys.argv[1:]
    notebooks = sorted((ROOT / "notebooks").glob("[0-9][0-9]_*.ipynb"))
    built = {p.stem for p in notebooks}
    for path in notebooks:
        nb = json.loads(path.read_text(encoding="utf-8"))
        title, bio, pitch = nb["cells"][:3]
        if title["cell_type"] != "markdown" or pitch["cell_type"] != "markdown" or "say_bio()" not in _source(bio):
            raise SystemExit(f"{path.name}: does not open with a title, the bio cell and the pitch, refusing to overwrite it")
        number = int(path.stem[:2])
        changed = []
        for name, cell, new in (("title", title, header_markdown(number)), ("pitch", pitch, series_markdown(number, built))):
            if _source(cell) != new:
                cell["source"] = new.splitlines(keepends=True)
                changed.append(name)
        if not changed:
            print(f"current  {path.name}")
        elif check:
            print(f"differs  {path.name}: {' and '.join(changed)}")
        else:
            path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
            print(f"stamped  {path.name}: {' and '.join(changed)}")


if __name__ == "__main__":
    main()
