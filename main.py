"""Entry script for The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent."""

from pathlib import Path

TAGLINE = "I turn caffeine and stubbornness into shipped bounties: small agent, honest code, receipts on-chain, prizes claimed in the open."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the contest tagline to /output/entry.txt as UTF-8."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TAGLINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
