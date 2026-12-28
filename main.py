"""One ultra-polite rule for the shared office microwave.

Entry is 112 characters / 112 bytes (cap 160), one mechanism:
noon fish carries a tax of 2 apologies and 1 open window,
and Dana already collected all three on Friday.
"""

import os

ENTRY = (
    "Please, lovely colleagues, fish at noon costs 2 apologies and "
    "1 open window; Dana collected all three on Friday."
)
CAP = 160


def main():
    assert len(ENTRY) == 112, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 112
    assert len(ENTRY) <= CAP
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        try:
            os.chmod(path, 0o644)
        except PermissionError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
