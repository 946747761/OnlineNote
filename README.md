# OnlineNote/在线笔记编辑共享
An online document and note-taking server. The concept is inspired by Note.ms: simply opening a URL with a specific "Page ID" allows you to view and edit the corresponding content.

It utilizes SQLite for data persistence and Socket.IO to enable real-time synchronization.

Backend administration features have been added, allowing users to set notes as read-only or perform batch deletions of unused notes.

在线文档/笔记服务器。概念源于 Note.ms：打开某个“页面 ID”的 URL，即可查看并编辑对应内容；

使用 SQLite 持久化，使用 Socket.IO 实现实时同步。

添加后台管理功能，支持设置笔记只读，或者批量删除未使用的笔记

## Included Features/包含功能
* Pages as Documents: `/<page_id>` saves the page content, while `/<page_id>.md` renders the Markdown.
* Real-time Updates: Pages update instantly without requiring a refresh, and the cursor position is preserved whenever possible.
* Data Storage: Pages are stored in an SQLite database (`data/online_note.sqlite`).
* Note.ms Compatibility: Fully compatible usage—existing scripts and links can be used without modification.
* Admin Dashboard (Optional): List documents, delete entries, and toggle read-only status.
* Read-Only Control: Documents can be marked as `readonly`; however, they remain editable if the URL includes the correct `?pass=<INTERNAL_KEY>`.
* 页面即文档：`/<page_id>` 保存正文，`/<page_id>.md` 渲染 Markdown
* 无需刷新，实时更新页面并尽量保留光标位置
* 页面储存于 SQLite 数据库（`data/online_note.sqlite`）
* 向 Note.ms 的兼容用法（脚本/链接无需修改即可使用）
* 后台管理（可选）：列出文档、删除、切换只读
* 只读控制：文档可被标记为只读`readonly`；当 URL 带正确 `?pass=<INTERNAL_KEY>` 时仍可编辑

Management Features (See `config/config.py` for details) /管理特性（详见 `config/config.py`）
* Customize the name of the OnlineNote instance
* Lock a set of protected pages
* Set a welcome page (Optional: Redirects upon the first visit to `/`; defaults to a randomly generated page)
* Limit the maximum length of page text
* 自定义 OnlineNote 实例的名称
* 锁定一组受保护页面
* 设置欢迎页面（可选：首次访问 `/` 时跳转；默认直接随机生成）
* 限制页面文本最大长度

## How to use?/如何使用？
First, you need a Python version of 3.8 or higher. Run the following command in the project's root directory:

首先需要一个大于等于 3.8 版本的 Python。在项目根目录下运行

```
pip install -r requirements.txt
python3 app.py
```
Visit `http://127.0.0.1:5000` in your browser. Enjoy!

在浏览器访问 `http://127.0.0.1:5000`。享受吧！

## Put it on the server—like[cloud.linux99.cn](http://cloud.linux99.cn:5003/)/放到服务器上，像[cloud.linux99.cn](http://cloud.linux99.cn:5003/)
This is a Flask application; you can deploy it using the same methods you would use to deploy any Flask application.

For example, using Gunicorn and Nginx.

这是一个Flask应用，你可以使用部署任何Flask应用的方式部署它。

例如使用Gunicorn与Nginx。

## Configuration and Security Considerations/配置与安全注意
You need to create `config.py` within the `config/` directory to override the default configuration settings (do *not* directly modify `config/defaults.py`).

Key settings to focus on:

*   `INTERNAL_KEY`: Used with `?pass=<INTERNAL_KEY>` to synchronize the Socket pass (the password that enables editing/bypassing read-only mode).
*   `ADMIN_PASSWORD`: The password required to enable the `/admin` backend management interface (leave this blank to prevent the backend interface from being exposed).
*   `APP_SECRET_KEY`: The signing key for backend login sessions (it is recommended to set this to a sufficiently long, random string).

你需要在 `config/` 目录下创建 `config.py`，覆盖默认配置项（`config/defaults.py` 不要直接修改）。

重点关注：
* `INTERNAL_KEY`：用于 `?pass=<INTERNAL_KEY>` 与 Socket 同步 pass（可编辑/绕过只读的口令）
* `ADMIN_PASSWORD`：启用 `/admin` 后台管理的密码（留空则不会暴露后台）
* `APP_SECRET_KEY`：后台登录会话签名密钥（建议设置为足够长的随机字符串）

## Backend Management (Optional)/后台管理（可选）
When `ADMIN_PASSWORD` is set (non-empty), access the admin interface at:

* `http://<host>/admin`

The admin dashboard supports the following features:

*   View all saved pages (including those in read-only mode)
*   Delete pages
*   Toggle the read-only/editable status for individual pages
*   Batch delete: "Select All and Delete"

当 `ADMIN_PASSWORD` 非空时，访问：

* `http://<host>/admin`

后台支持：
* 查看所有已保存页面（包含只读状态）
* 删除页面
* 切换单个页面的只读/允许编辑
* 批量“全选删除页面”

## First visit to `/`/首次访问 `/`
By default, the first time you visit `/`, a page is randomly generated directly based on the parameter rules. If you wish to display a welcome page instead, set `SHOW_WELCOME=True` and configure `WELCOME_PAGE`.

默认情况下首次访问 `/` 会直接按参数规则随机生成页面；如果你希望显示欢迎页，设置 `SHOW_WELCOME=True` 并配置 `WELCOME_PAGE`。

## Donations/捐赠

Donating to this project is OPTIONAL. But feel free to buy me a coffee if you appreciate my works.

捐赠本项目 并不是必需的。但是如果我的项目对你有所帮助，为什么不考虑一下给我买杯咖啡呢？

![f046ee2b3d11f142041586e7fe2b62d5](https://raw.githubusercontent.com/946747761/OnlineNote/refs/heads/main/README_images/wechatcode.jpg)
