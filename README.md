# MBTI 人格百科（MkDocs + Material）

基于 **MkDocs + mkdocs-material** 的静态文档站，支持本地预览与一键发布到 GitHub Pages。

## 快速开始

```bash
# 1. 创建虚拟环境并安装依赖（推荐，避免 command not found）
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2. 本地预览（热更新）
mkdocs serve
# 浏览器打开 http://127.0.0.1:8000

# 3. 退出虚拟环境（关掉预览后可随时执行）
deactivate

# 4. 发布到 GitHub Pages（需先激活虚拟环境）
mkdocs gh-deploy
```

若未激活虚拟环境，也可用：

```bash
.venv/bin/mkdocs serve
# 或
python3 -m mkdocs serve
```

### 退出虚拟环境

提示符前有 `(.venv)` 时，执行：

```bash
deactivate
```

退出后 `mkdocs` 命令会再次找不到；下次预览先 `source .venv/bin/activate`。

### 本地地址带 `/1009MkDocs/` 怎么办？

`mkdocs.yml` 里的 `site_url` 若写成 `https://xxx.github.io/1009MkDocs/`，本地预览也会带上这段路径。

- **本地**：保持 `site_url: http://127.0.0.1:8000/`，地址就是 http://127.0.0.1:8000/
- **发布到 GitHub 项目页**：发布前改成 `site_url: https://你的用户名.github.io/1009MkDocs/`，线上才能正确加载资源
## 写作规范（SEO）

在 `docs/` 下新建 `.md` 文件，**头部必须写 frontmatter**：

```markdown
---
title: INTJ 建筑师
page_title: INTJ 建筑师人格详解 - 性格特征、优势与职业建议
description: 完整 SEO 摘要写这里，可以稍长。
---

正文内容...（不必再写一级标题 #，hooks 会用 page_title 自动生成）
```

| 字段 | 用途 |
|------|------|
| `title` | **短**：左侧导航 |
| `page_title` | **长**：正文页大标题（由 `hooks.py` 注入） |
| `description` | SEO：`<meta name="description">` |

### 新建文章要不要改 `mkdocs.yml`？

**不用。** 已启用 `awesome-pages`，导航按 `docs/` 目录自动生成：

| 你要做的事 | 操作 |
|------------|------|
| 加一篇指南 | 把 md 放进 `docs/guide/` |
| 加一种人格 | 把 md 放进 `docs/types/` |
| 加全新栏目 | 新建文件夹，例如 `docs/blog/xxx.md` |

侧边栏标题来自 frontmatter 的 `title`。若要改**分组名或顺序**，只改对应目录里的 `.pages`（例如 `docs/guide/.pages`），不必改 `mkdocs.yml`。

`.pages` 里的 `...` 表示「该目录下其余文件自动收录」。

## 发布前配置

编辑 `mkdocs.yml`，把占位符换成你的 GitHub 信息：

```yaml
site_url: https://YOUR_USERNAME.github.io/1009MkDocs/  # 项目页必须带仓库名路径
repo_name: YOUR_USERNAME/1009MkDocs
repo_url: https://github.com/YOUR_USERNAME/1009MkDocs
```

然后：

1. 把本仓库推到 GitHub（默认分支建议 `main`）
2. 仓库 Settings → Pages → Source 选 **gh-pages** 分支
3. 执行 `mkdocs gh-deploy`

`gh-deploy` 会自动：构建静态 HTML → 提交并推送到 `gh-pages` → GitHub Pages 立刻更新。

## 目录结构

按「人格百科」12 栏骨架组织（详见根目录 `结构.md`），正文多为占位，可直接补写：

```
docs/
├── index.md
├── 01-mbti-basics/           # MBTI 入门
├── 02-four-dimensions/       # 四个维度
├── 03-sixteen-types/         # 16 型（含 analyst/diplomats/sentinels/explorers）
├── 04-cognitive-functions/   # 荣格认知功能
├── 05-type-development/      # 人格发展
├── 06-type-comparisons/      # 人格对比
├── 07-relationships/         # 人际关系
├── 08-career-and-learning/   # 职业与学习
├── 09-mbti-in-popular-culture/
├── 10-science-and-criticism/
├── 11-tools-and-resources/
└── 12-about/
```
