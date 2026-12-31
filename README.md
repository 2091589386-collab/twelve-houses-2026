# 2026 · 十二间小房子

个人年度纪念站点。仓库里只保留一个自包含的 `index.html`（约 45MB，内嵌全部图片与字体、无后端、无外部请求），部署时由脚本拆成静态资源。

- 仓库：https://github.com/2091589386-collab/twelve-houses-2026
- 网址：https://2091589386-collab.github.io/twelve-houses-2026/

## 静态资源拆分

在本地或 CI 中用 `tools/split_site.py` 把 379 处内嵌图片/字体拆成 334 个带内容哈希的独立文件（`dist/_assets/`），`index.html` 从 43MB 降到约 0.44MB，单文件均小于 1MB：

```bash
python3 tools/split_site.py        # index.html -> dist/
```

拆分版已与原版逐屏、逐月交互对比，画面一致、无控制台报错。拆分后首屏只加载 HTML（0.44MB），图片按需并行加载并可长期缓存，绕过 GitHub Pages 与 Cloudflare 的 25MiB 单文件限制。

## 目录

| 路径 | 说明 |
|---|---|
| `index.html` | 站点源文件（单文件版） |
| `tools/split_site.py` | 拆分脚本，产出 `dist/`（不提交） |
| `.github/workflows/cloudflare-pages.yml` | 推送到 `main` 后自动拆分并部署到 Cloudflare Pages |
| `robots.txt` | 禁止搜索引擎抓取 |

## 部署

托管在 GitHub Pages（仓库公开），`main` 分支每次推送由 `.github/workflows/pages.yml` 自动拆分资源并部署。

- 网址：https://2091589386-collab.github.io/twelve-houses-2026/

## 更新方法

修改 `/workspace/index.html` 后：

```bash
cd /workspace
git add index.html
git commit -m "更新说明"
git push origin main
```

推送后 GitHub Actions 会自动运行拆分脚本并部署，约 1–2 分钟生效。因为源文件 45MB，每次提交都会让仓库历史增加约 45MB（建议仓库不超过 1GB）；更新频繁时可只保留一次提交：

```bash
git add index.html && git commit --amend --no-edit && git push --force-with-lease origin main
```

## 隐私说明

页面包含真人照片、昵称和地点等个人内容，公开仓库意味着源码和照片对所有人可见。`robots.txt` 与 `_headers` 设置了禁止搜索引擎抓取/收录，但无法阻止拿到链接的人直接访问。
