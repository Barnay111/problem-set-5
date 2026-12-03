"""PS5, задача 4: домены отправителей из заголовков "From:".

Домен — часть адреса после знака @.
"""
import re

from mailtools import load_mailbox, save_report

SENDER_DOMAIN = re.compile(r"^From: \S+?@(?P<domain>[\w.-]+)", re.MULTILINE)


def main() -> None:
    domains = [match["domain"] for match in SENDER_DOMAIN.finditer(load_mailbox())]
    rows = [f"{number:>2}. {domain}" for number, domain in enumerate(domains, start=1)]
    save_report(4, f"Доменов в заголовках From: {len(domains)}", rows)


if __name__ == "__main__":
    main()
