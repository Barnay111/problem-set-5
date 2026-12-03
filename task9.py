"""PS5, задача 9: IP-адреса из заголовков "Received:".

Регулярное выражение принимает только настоящие октеты 0–255,
поэтому строки вроде 999.1.1.1 адресом не считаются.
"""
import re

from mailtools import load_mailbox, save_report

OCTET = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
IP_ADDRESS = re.compile(rf"(?<![\d.]){OCTET}(?:\.{OCTET}){{3}}(?!\.?\d)")
RECEIVED_LINE = re.compile(r"^Received:.*$", re.MULTILINE)


def main() -> None:
    addresses = [
        address
        for line in RECEIVED_LINE.findall(load_mailbox())
        for address in IP_ADDRESS.findall(line)
    ]
    save_report(9, f"IP-адресов в заголовках Received: {len(addresses)}", addresses)


if __name__ == "__main__":
    main()
