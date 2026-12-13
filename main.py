"""One line to your boss you'd never send (<=200 characters).

Draft notes / alternatives considered:
- Generic stolen-idea line: relatable, but no exact moment named.
- Friday 6 p.m. "quick question" that becomes a Monday deadline:
  specific and common, though the punchline is well worn.
- My 2 a.m. fix re-presented at the 9 a.m. all-hands as the boss's
  "overnight breakthrough", ending on invoicing as a ghostwriter:
  names the exact moment, sounds typed-and-deleted, and the last
  clause reframes the job. Likely revision.
"""
import os

# Revision: ghostwriter version — exact 2 a.m. / 9 a.m. moment and a
# closing reframe instead of a generic stolen-idea complaint.
ENTRY = (
    "Congrats on presenting my 2 a.m. fix at the 9 a.m. all-hands as "
    "your 'overnight breakthrough' — next time I'll invoice you as "
    "your ghostwriter, not your employee."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
