"""数据库操作模块——建表、增、删、查"""

import sqlite3


def init_db(db_path: str) -> None:
    """初始化数据库，创建 expenses 表（如果不存在）"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            amount   REAL    NOT NULL,
            category TEXT    NOT NULL,
            date     TEXT    NOT NULL,
            note     TEXT    DEFAULT ''
        )
    """)
    conn.commit()
    conn.close()


def add_expense(db_path: str, amount: float, category: str, date: str, note: str) -> None:
    """插入一条账目"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (amount, category, date, note)
    )
    conn.commit()
    conn.close()


def get_expenses(db_path: str, month: str | None = None, category: str | None = None) -> list[dict]:
    """
    查询账目列表，支持按月份和分类筛选。
    返回 list[dict]，每个 dict 包含 id, amount, category, date, note。
    """
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  # 让结果支持 dict 式访问
    cursor = conn.cursor()

    sql = "SELECT id, amount, category, date, note FROM expenses WHERE 1=1"
    params: list = []

    if month:
        # month 格式: "YYYY-MM"
        sql += " AND strftime('%Y-%m', date) = ?"
        params.append(month)

    if category:
        sql += " AND category = ?"
        params.append(category)

    sql += " ORDER BY date DESC, id DESC"

    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]


def delete_expense(db_path: str, expense_id: int) -> bool:
    """
    按 ID 删除一条账目。
    返回 True 表示删除成功，False 表示 ID 不存在。
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    deleted = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return deleted
