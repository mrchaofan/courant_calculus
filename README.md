# 微积分和数学分析引论 · 第一卷

英文版与中文版共用原书扫描。编辑各章的 Markdown 后，运行构建脚本即可更新静态网页。

[在线阅读英文版](https://mrchaofan.github.io/courant_calculus/) · [在线阅读中文版](https://mrchaofan.github.io/courant_calculus/zh/)

中文版采用机器辅助翻译，已对照扫描页校订部分定义、证明、习题和数学记号。

## 源文件

| 路径 | 内容 |
| --- | --- |
| `source/` | 原书 PDF |
| `source/scans/` | 完整扫描页和两种语言共用的公式、插图裁片 |
| `source/assets/` | 共用样式、脚本、字体和首页插图 |
| `source/en/`、`source/zh/` | 各自的 `markdown/` 和语言专用裁片 |

Markdown 中的图片和章节链接以该 Markdown 文件的位置为基准。例如，从 `source/zh/markdown/` 可用 `../../scans/p0183.png` 引用原页，用 `chapter-02.md#page-183` 引用同语言章节。构建时，脚本会分别生成网页和发布版 Markdown 所需的相对链接。

英文 Markdown 可用 `$...$` 编写行内公式，用单独一段的 `$$...$$` 编写独立公式。构建时会将它们转换为浏览器原生的 MathML。较长的推导和插图也可以直接引用原书裁片。

## 构建与预览

在项目根目录执行以下命令。

```sh
python3 -m pip install -r tools/requirements.txt
python3 tools/build.py
```

打开 `output/index.html` 阅读英文版，或打开 `output/zh/index.html` 阅读中文版。也可以运行 `python3 -m http.server 8000 --directory output`，然后访问 `http://localhost:8000/`。

默认资源目录为 `output/assets/`。以下命令将其改为 `output/static/book/`。

```sh
python3 tools/build.py --asset-prefix static/book
```

两种语言的图片、字体、样式和脚本引用会随之更新。每次构建都会替换 `output/`。该目录已加入 `.gitignore`。

## 发布

将 `output/` 的内容放在静态服务器的目标目录即可，站点支持部署在域名根路径或任意子路径。

使用 GitHub Pages 时，在仓库的 **Settings → Pages → Source** 中选择 **GitHub Actions**。推送到 `main` 会触发构建并发布 `output/`；也可以在 **Actions → Publish to GitHub Pages** 中选择 **Run workflow** 手动发布。
