"""PS5, задача 5: оценки спам-фильтра из поля "X-DSPAM-Confidence:".

X-DSPAM-Confidence: 0.7558 -> 0.7558
"""
from mailbox_core import RegexExtractor, run_task

CONFIDENCES = RegexExtractor(r"^X-DSPAM-Confidence:\s*(\d+\.\d+)", title="Значений X-DSPAM-Confidence")

if __name__ == "__main__":
    run_task(CONFIDENCES)
