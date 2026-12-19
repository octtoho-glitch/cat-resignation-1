import os

# Formal resignation, 18 words: seven years of service, one empty bowl.
# Draft note: effective immediately borrows the language of an office memo.
# Seven years gives the cat a long, loyal service record.
# The 6 a.m. review is really the daily yowl at the bedroom door.
# An empty bowl is the failed performance metric that matters.
# The cat never raises its voice; the formality does the scolding.
# Ending on the bowl keeps the grievance concrete and visible.
TEXT = (
    "Effective immediately, I resign: after seven years, my 6 a.m. "
    "performance reviews still end with an empty bowl."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
