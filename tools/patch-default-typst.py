#!/usr/bin/env python3
"""Patch pandoc's default typst template with thesis metadata fields.

Usage:
    python3 patch-default-typst.py <path-to-default.typst>

`pandoc -D typst` で吐いたテンプレートの `cols: ..., doc, )` 部分に、
表紙で使うメタデータを差し込む。
"""

import sys
from pathlib import Path

MARKER = "  cols: $if(columns)$$columns$$else$1$endif$,\n  doc,\n)"

EXTRA = """  cols: $if(columns)$$columns$$else$1$endif$,

  $if(student-id)$
    student-id: [$student-id$],
  $endif$

  $if(university)$
    university: [$university$],
  $endif$

  $if(graduate-school)$
    graduate-school: [$graduate-school$],
  $endif$

  $if(department)$
    department: [$department$],
  $endif$

  $if(course)$
    course: [$course$],
  $endif$

  $if(laboratory)$
    laboratory: [$laboratory$],
  $endif$

  $if(chief-examiner)$
    chief-examiner: [$chief-examiner$],
  $endif$

  $if(examiner1)$
    examiner1: [$examiner1$],
  $endif$

  $if(examiner2)$
    examiner2: [$examiner2$],
  $endif$

  $if(supervisor)$
    supervisor: [$supervisor$],
  $endif$

  $if(submission-year)$
    submission-year: [$submission-year$],
  $endif$

  $if(submission-month)$
    submission-month: [$submission-month$],
  $endif$

  $if(submission-day)$
    submission-day: [$submission-day$],
  $endif$

    doc,
  )"""

def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path-to-default.typst>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    text = path.read_text()

    if MARKER not in text:
        print(
            "ERROR: Pandoc default.typst layout has changed; "
            "metadata bridge marker was not found.",
            file=sys.stderr,
        )
        return 1

    path.write_text(text.replace(MARKER, EXTRA, 1))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
