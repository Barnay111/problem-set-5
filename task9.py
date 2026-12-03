"""PS5, задача 9: IP-адреса из полей "Received:".

Received: ... [134.68.220.122]) -> 134.68.220.122
Шаблон принимает только настоящие октеты 0–255.
"""
from mailbox_core import RegexExtractor, run_task

OCTET = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
IPV4 = rf"(?<![\d.]){OCTET}(?:\.{OCTET}){{3}}(?!\.?\d)"

RECEIVED_IPS = RegexExtractor(
    IPV4,
    title="IP-адресов в Received",
    line_filter=lambda line: line.startswith("Received:"),
)

if __name__ == "__main__":
    run_task(RECEIVED_IPS)
