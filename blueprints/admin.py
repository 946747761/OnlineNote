import os
import secrets
import sqlite3
from functools import wraps

from flask import (
    Blueprint,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from config import ADMIN_PASSWORD, SITE_NAME, USE_SHARE

MAIN_DATABASE = "data/online_note.sqlite"
SHARE_DATABASE = os.path.join(os.path.dirname(__file__), "data/share_id.sqlite")

# 旧版 Flask 的 Blueprint() 不支持 strict_slashes；在首页路由上单独设置（见 dashboard）
admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def _admin_conn():
    db = sqlite3.connect(MAIN_DATABASE, timeout=30)
    db.execute("PRAGMA journal_mode = WAL")
    return db


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not ADMIN_PASSWORD:
            abort(404)
        if not session.get("admin_ok"):
            return redirect(url_for("admin.login", next=request.path))
        return view(*args, **kwargs)

    return wrapped


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if not ADMIN_PASSWORD:
        abort(404)
    if session.get("admin_ok"):
        return redirect(url_for("admin.dashboard"))
    err = None
    if request.method == "POST":
        pwd = request.form.get("password") or ""
        if secrets.compare_digest(pwd, ADMIN_PASSWORD):
            session["admin_ok"] = True
            session.permanent = True
            nxt = request.args.get("next") or ""
            if nxt.startswith("/") and not nxt.startswith("//"):
                return redirect(nxt)
            return redirect(url_for("admin.dashboard"))
        err = "密码错误"
    return render_template("admin/login.j2", site_name=SITE_NAME, error=err)


@admin_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    session.pop("admin_ok", None)
    return redirect(url_for("admin.login"))


@admin_bp.route("/", strict_slashes=False)
@login_required
def dashboard():
    db = _admin_conn()
    try:
        cur = db.cursor()
        rows = cur.execute(
            """
            SELECT id,
                   length(text) AS byte_len,
                   COALESCE(readonly, 0) AS ro
            FROM pages
            ORDER BY id COLLATE NOCASE
            """
        ).fetchall()
    finally:
        db.close()
    return render_template(
        "admin/dashboard.j2",
        site_name=SITE_NAME,
        pages=rows,
    )


@admin_bp.route("/page/<path:page_id>/delete", methods=["POST"])
@login_required
def page_delete(page_id):
    db = _admin_conn()
    try:
        cur = db.cursor()
        cur.execute("DELETE FROM pages WHERE id = ?", (page_id,))
        if USE_SHARE and cur.rowcount:
            sdb = sqlite3.connect(SHARE_DATABASE, timeout=30)
            try:
                sdb.execute("DELETE FROM share_id WHERE target = ?", (page_id,))
                sdb.commit()
            finally:
                sdb.close()
        db.commit()
        flash(f"已删除：{page_id}", "ok")
    finally:
        db.close()
    return redirect(url_for("admin.dashboard"))


@admin_bp.route("/page/<path:page_id>/readonly", methods=["POST"])
@login_required
def page_readonly(page_id):
    ro = 1 if request.form.get("readonly") == "1" else 0
    db = _admin_conn()
    try:
        cur = db.cursor()
        row = cur.execute("SELECT 1 FROM pages WHERE id = ?", (page_id,)).fetchone()
        if row is None:
            flash(f"页面不存在：{page_id}", "err")
        else:
            cur.execute("UPDATE pages SET readonly = ? WHERE id = ?", (ro, page_id))
            db.commit()
            flash(
                f"已设为{'只读' if ro else '可编辑'}：{page_id}",
                "ok",
            )
    finally:
        db.close()
    return redirect(url_for("admin.dashboard"))


@admin_bp.route("/batch/delete", methods=["POST"])
@login_required
def batch_delete():
    page_ids = request.form.getlist("page_ids")
    if not page_ids:
        flash("未选择任何页面", "err")
        return redirect(url_for("admin.dashboard"))

    db = _admin_conn()
    try:
        cur = db.cursor()
        for pid in page_ids:
            cur.execute("DELETE FROM pages WHERE id = ?", (pid,))
            if USE_SHARE:
                sdb = sqlite3.connect(SHARE_DATABASE, timeout=30)
                try:
                    sdb.execute("DELETE FROM share_id WHERE target = ?", (pid,))
                    sdb.commit()
                finally:
                    sdb.close()
        db.commit()
        flash(f"已删除 {len(page_ids)} 个页面", "ok")
    finally:
        db.close()

    return redirect(url_for("admin.dashboard"))
