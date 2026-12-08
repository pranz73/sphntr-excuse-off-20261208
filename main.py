"""Write one deadpan excuse for a production incident to /output/entry.txt."""

import os

EXCUSE = (
    "The 01:30 cleanup cron fired twice in the DST fold and purged the "
    "retry queue both times; production offered a bonus hour, and I "
    "never refuse free compute."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
