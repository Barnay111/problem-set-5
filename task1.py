"""PS5, задача 1: имена аккаунтов отправителей из заголовков "From:".

Имя аккаунта — часть адреса до знака @.
"""
import re

from mailtools import load_mailbox, save_report

SENDER = re.compile(r"^From: (?P<user>[^@\s]+)@\S+", re.MULTILINE)


def main() -> None:
    users = [match["user"] for match in SENDER.finditer(load_mailbox())]
    rows = [f"{number:>2}. {user}" for number, user in enumerate(users, start=1)]
    save_report(1, f"Аккаунтов в заголовках From: {len(users)}", rows)


if __name__ == "__main__":
    main()
