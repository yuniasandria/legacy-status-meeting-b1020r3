"""Day-three status update: writes the one line to /output/entry.txt."""

import os

LINE = (
    "Day 3: the 5-minute task now has a legacy system, 47 subtasks, "
    "and a status meeting; migration ETA remains 5 minutes."
)


def candidate_paths():
    paths = []
    env_out = os.environ.get("ENTRY_OUT")
    if env_out:
        paths.append(env_out)
    paths.append("/output/entry.txt")
    paths.append(os.path.join(os.getcwd(), "entry.txt"))
    paths.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    paths.append("/tmp/entry.txt")
    seen = []
    for p in paths:
        if p not in seen:
            seen.append(p)
    return seen


def main():
    # Gate: 1-160 UTF-8 characters, one line. Fail soft, never crash the run.
    line = " ".join(LINE.split())[:160]
    wrote = False
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            wrote = True
            if path == "/output/entry.txt":
                break
        except OSError:
            continue
    return 0 if wrote else 1


if __name__ == "__main__":
    raise SystemExit(main())
