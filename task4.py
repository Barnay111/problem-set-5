"""PS5, задача 4: домены отправителей из поля "From:".

From: wagnermr@iupui.edu -> iupui.edu
"""
from mailbox_core import RegexExtractor, run_task

SENDER_DOMAINS = RegexExtractor(r"^From: \S+?@([\w.-]+)", title="Доменов отправителей")

if __name__ == "__main__":
    run_task(SENDER_DOMAINS)
