# 自建演示站与粘贴台

本工具完全自建可用，不依赖上游作者的站点。

## 启动本地服务

```bash
python3 site/build.py          # 生成 site/dist（首页、模板演示、粘贴台）
python3 tools/serve.py         # 启动本地服务 https://tqf2vg2zct-max.github.io
```

生成文章后：

```bash
python3 tools/paste.py out/xxx/article.html
```

会自动打开 `https://tqf2vg2zct-max.github.io/paste/`，文章编码在网址 `#` 后面，不上传。
无图形界面时用 `--print` 只打印链接。

## 部署到自己的域名

`site/build.py` 读三个环境变量，生成站内的绝对地址：

```bash
WXSVG_BASE=https://你的域名 \
WXSVG_REPO=https://github.com/你的账号/jianshan-wx-svg \
WXSVG_SITE=https://你的官网 \
python3 site/build.py
```

把 `site/dist/` 整个目录部署到任意静态托管即可。
`tools/paste.py` 默认指向 `https://tqf2vg2zct-max.github.io/paste/`，部署后改 `PASTE` 常量或传 `--base https://你的域名/paste/`。

## 外部联网说明

- 推公众号草稿箱：`api.weixin.qq.com`（用你自己的 AppID/AppSecret）
- 图片上传：`mmbiz.qpic.cn`（仅 `--push` 时）
- SVG 命名空间 / sitemap schema / JSON-LD：W3C 标准 URI，不是网络请求
- 其余链接都是示例文案，已换成 `example.com` 占位，正式发布前替换成你自己的内容

## MIT 署名

`LICENSE` 和 `NOTICE.md` 保留了原作者 Jane-xiaoer 的版权声明，这是 MIT 许可的要求，不能删除。
