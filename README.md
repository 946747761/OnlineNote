# NotePaper
在线文档/笔记服务器。概念源于 Note.ms：打开某个“页面 ID”的 URL，即可查看并编辑对应内容；使用 SQLite 持久化，使用 Socket.IO 实现实时同步。

## 包含功能
* 页面即文档：`/<page_id>` 保存正文，`/<page_id>.md` 渲染 Markdown
* 无需刷新，实时更新页面并尽量保留光标位置
* 可选的等宽字体（Query string: `mono`/`m`）
* TeX 数学公式支持（行内 `$...$`）
* 根路径可重定向到随机双单词页面（Query string: `words`/`w`）
* 页面储存于 SQLite 数据库（`data/online_note.sqlite`）
* 向 Note.ms 的兼容用法（脚本/链接无需修改即可使用）
* 后台管理（可选）：列出文档、删除、切换只读
* 只读控制：文档可被标记为 `readonly`；当 URL 带正确 `?pass=<INTERNAL_KEY>` 时仍可编辑

管理特性（详见 `config/config.py`）
* 自定义 NotePaper 实例的名称
* 锁定一组受保护页面
* 设置欢迎页面（可选：首次访问 `/` 时跳转；默认直接随机生成）
* 限制页面文本最大长度

### TeX
NotePaper的md页面支持行内LaTeX数学公式的渲染。公式需要写在两个"$"符号之间。
```markdown
## Fundamental theorem of calculus

$\int_{a}^{b} f'(t) \, dt = f(b) - f(a)$
```

### 等宽字体

在Query string中添加`mono`或`m`参数。

例：`https://notepaper.example.com/my-code-snippet?mono`

### 双单词页面名

访问根目录时，在Query string中添加`words`或`w`参数。

例：`https://notepaper.example.com/?words`

这将跳转到一个名字由2个常见英语单词组成的页面。

## 如何使用？
首先需要一个大于等于 3.8 版本的 Python。在项目根目录下运行
```
pip install -r requirements.txt
python3 app.py
```
在浏览器访问 `http://127.0.0.1:5000`。Enjoy！

## 我想放到服务器上，像[note.ect.fyi](https://note.ect.fyi/)
这是一个Flask应用，你可以使用部署任何Flask应用的方式部署它。

例如使用Gunicorn与Nginx。

## 配置与安全注意
你需要在 `config/` 目录下创建 `config.py`，覆盖默认配置项（`config/defaults.py` 不要直接修改）。

重点关注：
* `INTERNAL_KEY`：用于 `?pass=<INTERNAL_KEY>` 与 Socket 同步 pass（可编辑/绕过只读的口令）
* `ADMIN_PASSWORD`：启用 `/admin` 后台管理的密码（留空则不会暴露后台）
* `APP_SECRET_KEY`：后台登录会话签名密钥（建议设置为足够长的随机字符串）

## 后台管理（可选）
当 `ADMIN_PASSWORD` 非空时，访问：
* `http://<host>/admin`

后台支持：
* 查看所有已保存页面（包含只读状态）
* 删除页面
* 切换单个页面的只读/允许编辑
* 批量“全选删除页面”

## 首次访问 `/`
默认情况下首次访问 `/` 会直接按参数规则随机生成页面；如果你希望显示欢迎页，设置 `SHOW_WELCOME=True` 并配置 `WELCOME_PAGE`。
