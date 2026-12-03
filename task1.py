"""PS5, задача 1: имена аккаунтов отправителей из поля "From:".

From: wagnermr@iupui.edu -> wagnermr
"""
from mailbox_core import RegexExtractor, run_task

SENDER_ACCOUNTS = RegexExtractor(r"^From: ([^@\s]+)@", title="Аккаунтов отправителей")

if __name__ == "__main__":
    run_task(SENDER_ACCOUNTS)
