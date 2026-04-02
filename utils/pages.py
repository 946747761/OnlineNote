"""SQLite pages 表读写辅助（含 readonly 列）。"""


def get_page_text_and_readonly(cur, page_id):
    row = cur.execute(
        "SELECT text, COALESCE(readonly, 0) FROM pages WHERE id = ?",
        (page_id,),
    ).fetchone()
    if row is None:
        return "", False
    return row[0], bool(row[1])


def save_page_text(cur, page_id, text, allow_readonly_override=False):
    """
    写入页面正文。若页面为只读则返回 False；新页面会插入 readonly=0。
    调用方负责 commit。
    """
    if page_id == "admin":
        return False
    row = cur.execute(
        "SELECT COALESCE(readonly, 0) FROM pages WHERE id = ?",
        (page_id,),
    ).fetchone()
    if row is not None and row[0] and not allow_readonly_override:
        return False
    if row is None:
        cur.execute(
            "INSERT INTO pages (id, text, readonly) VALUES (?, ?, 0)",
            (page_id, text),
        )
    else:
        cur.execute("UPDATE pages SET text = ? WHERE id = ?", (text, page_id))
    return True
