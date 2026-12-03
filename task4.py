"""PS5, задача 4: домены отправителей из заголовков "From:".

Домен — часть адреса после знака @.
"""
import re

from mailtools import load_mailbox, save_report

SENDER_DOMAIN = re.compile(r"^From: \S+?@(?P<domain>[\w.-]+)", re.MULTILINE)


def main() -> None:
    domains = [match["domain"] for match in SENDER_DOMAIN.finditer(load_mailbox())]
    save_report(f"Доменов в заголовках From: {len(domains)}", domains)


if __name__ == "__main__":
    main()
