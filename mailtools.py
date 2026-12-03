"""Общие функции для задач Problem Set 5: чтение архива и сохранение отчёта."""
from pathlib import Path

FOLDER = Path(__file__).parent


def load_mailbox() -> str:
    return (FOLDER / "mailbox.txt").read_text(encoding="utf-8")


def save_report(task: int, title: str, items: list[str]) -> None:
    """Печатает отчёт и сохраняет его в output<номер задачи>.txt."""
    report = "\n".join([title, *items])
    print(report)
    (FOLDER / f"output{task}.txt").write_text(report + "\n", encoding="utf-8")
