"""Общие функции для задач Problem Set 5: чтение архива и сохранение отчёта."""
from pathlib import Path

FOLDER = Path(__file__).parent


def load_mailbox() -> str:
    return (FOLDER / "mailbox.txt").read_text(encoding="utf-8")


def save_report(title: str, items: list[str]) -> None:
    """Печатает заголовок и найденные значения; в output.txt — только значения."""
    print(title)
    print(*items, sep="\n")
    (FOLDER / "output.txt").write_text("".join(f"{item}\n" for item in items), encoding="utf-8")
