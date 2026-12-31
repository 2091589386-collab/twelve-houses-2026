# 2026 · 十二间小房子

个人年度纪念站点，纯静态单页：`index.html`（约 45MB）内嵌全部图片与字体，无后端、无外部请求。

- 仓库（私有）：https://github.com/2091589386-collab/twelve-houses-2026
- 预期网址（启用 Pages 后）：https://2091589386-collab.github.io/twelve-houses-2026/

## 部署状态

**GitHub Pages 当前未启用。** 仓库是私有的，而账号为 GitHub Free；免费套餐不允许从私有仓库发布 Pages（API 返回 `Your current plan does not support GitHub Pages for this repository.`）。

已准备好自动部署工作流 `.github/workflows/pages.yml`，启用条件二选一：

1. 升级到 GitHub Pro（仍保持私有仓库），在 Settings → Pages 把 Source 设为 **GitHub Actions**；
2. 把仓库改为公开（页面源码里的照片和配字将所有人可见，请先确认）。

启用后取消工作流里 `push` 触发器的注释，之后每次推送 `main` 会自动部署。注意：即使私有仓库 + Pro，Pages 站点本身仍是公开网址。

## 更新方法

在保存了 `index.html` 的环境里：

```bash
cd /workspace
# 修改 index.html 后
git add index.html
git commit -m "更新说明"
git push origin main
```

因为 `index.html` 有 45MB，每次提交都会让仓库历史增加约 45MB（GitHub 建议仓库不超过 1GB）。如果更新频繁，可只保留一次提交：

```bash
git add index.html
git commit --amend --no-edit
git push --force-with-lease origin main
```

## 说明

- `.gitignore` 只放行站点所需文件，`assets/`、`live2026/`、`live2026.zip` 等本地素材不会进入仓库。
- `robots.txt` 禁止搜索引擎抓取；如希望被收录可删除。
- 页面完全自包含，任何静态托管（Cloudflare Pages、Vercel、对象存储等）都可直接使用。
