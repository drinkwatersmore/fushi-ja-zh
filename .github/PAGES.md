# 静态站维护与可选发布

本站使用原生 HTML 和 CSS。页面在 `docs/`，中文位于根目录，英文和日文分别位于 `en/` 和 `ja/`。每种语言包含首页、下载、安装和常见问题。无需打包，也没有自动发布工作流。

## 本地预览

在仓库根目录执行以下命令，然后打开浏览器中的 `http://127.0.0.1:8080/`。仅供本机预览。

```bash
python3 -m http.server 8080 --bind 127.0.0.1 --directory docs
```

## 仓库所有者决定发布后

1. 核对 [GitHub Pages 发布说明](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)。当前预设网址为 `https://drinkwatersmore.github.io/fushi-ja-zh/`。若改用别的域名或路径，先替换 HTML、JSON-LD、站点地图、robots 和 llms 中的绝对地址。切勿误改 GitHub 附件链接。
2. 在 Settings → Pages 选择 Deploy from a branch，指定 `main` 与 `/docs`，保存。此后推送到所选分支可能触发更新。确认 12 个页面均可打开后再填写 Homepage。
3. 在 Google Search Console 和 Bing Webmaster Tools 添加上述网址前缀。使用 HTML 标签验证时，在 `docs/index.html` 内查找 `google-site-verification` 和 `msvalidate.01`，用平台给出的标签替换整行注释，再部署、验证。不要填入访问令牌或其他私钥。
4. 在两个站长平台分别提交 `https://drinkwatersmore.github.io/fushi-ja-zh/sitemap.xml`。项目子目录里的 `robots.txt` 供参考。爬虫只会把主机根目录的 `/robots.txt` 当作规则文件。若管理同账号根站，将 Sitemap 行合并到已有根文件，保留其他项目规则。
5. `llms.txt` 是可选索引。搜索、引用和推荐仍取决于各服务的收录规则与查询内容。

## 更新检查

- 同步核对三份 README、[版本说明模板](releases/TEMPLATE.md)、下载地址、字节数、哈希及许可。当前 Release 文案见 [本版记录](releases/v1.0.0.md)。
- 同步修改三语 HTML 的可见正文、标题、描述、社交分享元数据、JSON-LD 与 `llms.txt`。FAQ 的问答应与可见文本逐项相同。保留各页自身的 canonical、对应语言同类页面的 hreflang 和中文 x-default。
- 更改页面路径时同步修改 sitemap 和所有相对链接。无脚本模式下检查手机与桌面，验证页面、图片和直链，抽查安装步骤。旧版附件及标签保留原地址。
