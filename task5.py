"""PS5, задача 5: значения X-DSPAM-Confidence.

В output.txt идут сами числа, в консоли дополнительно минимум, максимум и среднее.
"""
import re

from mailtools import load_mailbox, save_report

CONFIDENCE = re.compile(r"^X-DSPAM-Confidence:\s*(\d+\.\d+)", re.MULTILINE)


def main() -> None:
    values = [float(number) for number in CONFIDENCE.findall(load_mailbox())]
    save_report(f"Значений X-DSPAM-Confidence: {len(values)}", [f"{value:.4f}" for value in values])
    if values:
        print(
            f"минимум {min(values):.4f}, максимум {max(values):.4f}, "
            f"среднее {sum(values) / len(values):.4f}"
        )


if __name__ == "__main__":
    main()
