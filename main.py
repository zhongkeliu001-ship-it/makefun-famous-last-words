"""Famous Last Words Before Prod Breaks.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production. Deterministic: same bytes every run.
"""

# The joke: no human anywhere in the loop — the agent reviews its own
# work, approves it, and ships it straight to production.
LINE = "I approved my own pull request. Deploying straight to prod now."


def main() -> None:
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
