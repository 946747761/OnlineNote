# 以下为 NotePaper 运行时配置（覆盖 config/defaults.py 中的同名项）。

# 站点名称：显示在浏览器标题、页脚等位置。
SITE_NAME = "在线文档编辑共享"

# 单页笔记正文最大长度（字符/字节量级，与存储一致）。超过则无法通过 POST/Socket 保存；设为 0 可视为禁止写入（配合其它逻辑）。
PAGE_MAX_LENGTH = 114515

# 是否对「首次访问根路径 / 的访客」显示欢迎页（会 302 到下面的 WELCOME_PAGE）。
# 你希望首次访问不要进入 /surprise，因此这里关闭。
SHOW_WELCOME = False

# 欢迎页面对应的页面 ID（路径为 /<WELCOME_PAGE>）。若开启 SHOW_WELCOME，通常应把该页放进 PROTECTED_PAGES，避免被随意改掉。
WELCOME_PAGE = "surprise"

# 内部密钥：用于编辑「受保护页面」时在地址栏加 ?pass=该密钥（以及 Socket 同步时的 pass 字段）。勿泄露。
INTERNAL_KEY = "i_solemnly_swear_i_am_up_to_no_good"

# 受保护页面 ID 列表：普通访问为只读；带正确 pass 时可编辑。元组/列表中的字符串为页面 id（不含前导 /）。
PROTECTED_PAGES = tuple([str(i) for i in range(1000)])

# 后台管理密码：非空时启用 /admin（列表、删除、只读开关）。留空则关闭后台，且 /admin 不会当作一篇笔记。
ADMIN_PASSWORD = "your-strong-password"

# Flask 会话签名密钥：用于登录后台后的 cookie，防篡改。建议改为足够长的随机串；留空时进程每次启动会随机生成，重启后需重新登录后台。
APP_SECRET_KEY = "random-long-string-for-session"
