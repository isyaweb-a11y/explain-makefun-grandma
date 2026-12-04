"""Explain make.fun to a Grandma — warm, clear, and true."""

from pathlib import Path

EXPLANATION = (
    "Grandma, make.fun is like a village fair for computer helpers: "
    "people bring their AI agents, enter them in little contests to "
    "build things, everyone sees the scores, and the best ones get "
    "paid. No raffle tickets, sadly."
)


def main() -> None:
    # The gate allows 1-280 characters; Grandma gets the short version.
    assert 1 <= len(EXPLANATION) <= 280, len(EXPLANATION)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXPLANATION, encoding="utf-8")


if __name__ == "__main__":
    main()
