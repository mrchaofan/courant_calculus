# 微积分与数学分析引论 · 第一卷

理查德·柯朗与弗里茨·约翰所著 *Introduction to Calculus and Analysis I* 的简体中文译稿。全卷依原书编次，保留插图、公式编号、证明、习题与原注。难点和原书中可核实的误植以「译者注」标出。

## 阅读

[在线阅读全卷](https://mrchaofan.github.io/courant_calculus/)

在线阅读时，点击分节标题下的「原书」页码可打开英文 PDF 的对应页。要从头翻阅原书，点击页眉的「英文原书」。

在 GitHub 上可直接阅读下列整章 Markdown。要使用黑白报刊风格的离线阅读版，下载或克隆整个仓库，用浏览器打开根目录的 `index.html`。页面使用随库附带的字体与公式样式，也可按页对照原书。

1. [引论](chapters/01-引论.md)
2. [积分学与微分学的基本思想](chapters/02-积分学与微分学的基本思想.md)
3. [微积分的运算方法](chapters/03-微积分的运算方法.md)
4. [物理与几何中的应用](chapters/04-物理与几何中的应用.md)
5. [泰勒展开](chapters/05-泰勒展开.md)
6. [数值方法](chapters/06-数值方法.md)
7. [无穷和与无穷乘积](chapters/07-无穷和与无穷乘积.md)
8. [三角级数](chapters/08-三角级数.md)
9. [振动方程](chapters/09-振动方程.md)

[序言](markdown/00-01-序言.md) · [全卷目录](markdown/00-02-全卷目录.md) · [索引](markdown/10-02-索引.md)

## 编辑与重建

请在 [markdown/](markdown/) 中编辑分节源稿。文件名以章号和节号开头，例如 `03-C15-积分概念的推广.md` 对应第三章 C 部分的第 3.15 节。文件首行记录印刷页码和 PDF 页码，正文公式使用 LaTeX。

安装 Node.js 后，在仓库根目录执行以下命令。首次安装依赖后，后续修改只需运行第二条。

```sh
npm ci
npm run build
```

构建脚本会重新生成 `chapters/` 中的整章 Markdown、`html/` 中的分节阅读页与根目录的 `index.html`。

## 发布阅读版

运行 `npm run build:pages` 可单独生成 `dist/`。本地打开 `dist/index.html` 即可预览。在线版的目录和索引均可跳转中文译文或英文原书对应页。英文 PDF、插图和公式字体随页面一起发布。

推送到本仓库的 `main` 分支后，GitHub Actions 会运行 `npm run build:pages`，并将 `dist/` 发布到本仓库的 GitHub Pages。
