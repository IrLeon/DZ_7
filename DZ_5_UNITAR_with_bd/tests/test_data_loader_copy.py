

#запуск cd "cd DZ_5_UNITAR_with_bd"
#       python -m pytest tests

from pathlib import Path
import sqlite3
import pytest

from app.data_loader_copy import load_activity
from app.exceptions import DataFileError, InvalidRowError


def _create_db_with_rows(
    db_path: Path,
    create_sql: str,
    rows: list[tuple],
) -> None:
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(create_sql)
        if rows:
            placeholders = ", ".join("?" for _ in rows[0])
            conn.executemany(
                f"INSERT INTO activities VALUES ({placeholders})",
                rows,
            )
        conn.commit()
    finally:
        conn.close()


def test_missing_db_file_raises_data_file_error(tmp_path: Path) -> None:
    missing_db = tmp_path / "nonexistent.db"

    with pytest.raises(DataFileError, match="Файл БД не знайдено"):
        load_activity(missing_db)


def test_missing_activities_table_raises_data_file_error(tmp_path: Path) -> None:
    db_path = tmp_path / "no_table.db"
    conn = sqlite3.connect(db_path)
    try:
        conn.execute("CREATE TABLE other_table (id INTEGER)")
        conn.commit()
    finally:
        conn.close()

    with pytest.raises(DataFileError, match="Помилка читання БД"):
        load_activity(db_path)


def test_corrupted_db_file_raises_data_file_error(tmp_path: Path) -> None:
    db_path = tmp_path / "corrupted.db"
    db_path.write_text("this is not a sqlite database", encoding="utf-8")

    with pytest.raises(DataFileError, match="Помилка читання БД"):
        load_activity(db_path)


def test_missing_column_raises_data_file_error(tmp_path: Path) -> None:
    db_path = tmp_path / "missing_col.db"
    _create_db_with_rows(
        db_path=db_path,
        create_sql="CREATE TABLE activities (назва TEXT, ціна_грн REAL)",
        rows=[("футбол", 100.0)],
    )

    with pytest.raises(DataFileError, match="no such column"):
        load_activity(db_path)


@pytest.mark.parametrize(
    ("price_val", "days_val"),
    [
        ("не_число", 3),
        (100.0, "два"),
        (100.0, "2.5"),
    ],
)
def test_invalid_numeric_fields_raise_invalid_row_error(
    tmp_path: Path,
    price_val: object,
    days_val: object,
) -> None:
    db_path = tmp_path / "bad_types.db"
    _create_db_with_rows(
        db_path=db_path,
        create_sql=(
            "CREATE TABLE activities "
            "(назва TEXT, ціна_грн TEXT, днів_на_тиждень TEXT)"
        ),
        rows=[("шахи", price_val, days_val)],
    )

    with pytest.raises(InvalidRowError, match="невірний тип даних у числових полях"):
        load_activity(db_path)