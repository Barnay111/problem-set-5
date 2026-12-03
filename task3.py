"""PS5, задача 3: сколько писем в архиве (в output.txt сохраняется число).

Архив режется на письма регулярным выражением: разрез ставится
перед каждой строкой, которая начинается с "From ".
В консоли для наглядности показываем ещё и размер каждого письма.
"""
import re

from mailtools import load_mailbox, save_report

MESSAGE_START = re.compile(r"^(?=From )", re.MULTILINE)


def main() -> None:
    chunks = MESSAGE_START.split(load_mailbox())
    messages = [chunk for chunk in chunks if chunk.startswith("From ")]
    for number, message in enumerate(messages, start=1):
        print(f"письмо {number:>2}: {len(message.splitlines())} строк")
    save_report("Писем в архиве:", [str(len(messages))])


if __name__ == "__main__":
    main()
