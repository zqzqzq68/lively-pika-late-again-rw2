"""Write the one-line excuse app listing to the output file."""

from pathlib import Path

LISTING = (
    "Late Again? turns your worst morning into a boss-ready excuse "
    "in one tap. Pick how late you are, choose your audience, and "
    "get a line with just enough chaos to sound true: 'Sorry I'm "
    "late - my alarm snoozed me, my train ghosted me, and my "
    "coffee filed for divorce.' Save favourites, schedule a "
    "follow-up, and send it before the meeting starts. Download "
    "Late Again? today and arrive late, but legendary."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LISTING, encoding="utf-8")


if __name__ == "__main__":
    main()
