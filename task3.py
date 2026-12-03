"""PS5, задача 3: сколько писем в архиве и сколько строк в каждом.

Архив режется на письма регулярным выражением: разрез ставится
перед каждой строкой, которая начинается с "From ".
"""
import re

from mailtools import load_mailbox, save_report

MESSAGE_START = re.compile(r"^(?=From )", re.MULTILINE)


def main() -> None:
    chunks = MESSAGE_START.split(load_mailbox())
    messages = [chunk for chunk in chunks if chunk.startswith("From ")]
    rows = [
        f"письмо {number:>2}: {len(message.splitlines())} строк"
        for number, message in enumerate(messages, start=1)
    ]
    save_report(3, f"Писем в архиве: {len(messages)}", rows)


if __name__ == "__main__":
    main()
