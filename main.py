"""Emit a single spreadsheet-formula entry for the make.fun judge."""

import os


ENTRY = """The One-Cell List Cleaner (Google Sheets)

Paste your messy list in A2:A and this in B2:
=LET(c,MAP(A2:A,LAMBDA(x,LOWER(TRIM(x)))),SORT(UNIQUE(FILTER(c,c<>""))))

Example inputs in A2:A7:
"  ANA@Example.com "
ana@example.com
(blank)
Budi@Example.COM
" budi@example.com"
citra@example.com

It returns in B2:B4:
ana@example.com
budi@example.com
citra@example.com

Reach for it when a signup sheet or pasted mailing list needs deduping before a mail merge, instead of trimming, sorting, and deleting repeats by hand.

Error checklist:
- #REF! means something sits below B2 where the result must spill; clear that column.
- Start at A2, not A1, or the header becomes an entry; notes below the list in column A are included too.
- If commas are rejected, your locale wants semicolons between arguments.
- TRIM misses non-breaking spaces (CHAR 160) pasted from web pages, so look-alike twins can survive.
- Output is text: leading zeros in IDs stay, but numbers will not sum until converted back.
"""


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    # The grader may read the output as a different user than the one
    # running this program, so keep the file world-readable.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
