# 2026 · 十二间小房子

个人年度纪念站点。仓库里只保留一个自包含的 `index.html`（约 45MB，内嵌全部图片与字体、无后端、无外部请求），部署时由脚本拆成静态资源。

- 仓库（私有）：https://github.com/2091589386-collab/twelve-houses-2026

## 为什么需要拆分

GitHub Pages 免费账号不支持私有仓库；Cloudflare Pages 免费版单文件上限 25 MiB，45MB 的 `index.html` 超限。因此用 `tools/split_site.py` 把 379 处内嵌图片/字体拆成 334 个带内容哈希的独立文件（`dist/_assets/`），`index.html` 降到约 0.44MB：

```bash
python3 tools/split_site.py        # index.html -> dist/
```

拆分版已与原版逐屏、逐月交互对比，画面一致、无控制台报错。拆分后首屏只加载 HTML（0.44MB），图片按需并行加载并可长期缓存。

## 目录

| 路径 | 说明 |
|---|---|
| `index.html` | 站点源文件（单文件版） |
| `tools/split_site.py` | 拆分脚本，产出 `dist/`（不提交） |
| `.github/workflows/cloudflare-pages.yml` | 推送到 `main` 后自动拆分并部署到 Cloudflare Pages |
| `robots.txt` | 禁止搜索引擎抓取 |

## 部署

页面托管在 Cloudflare Pages，并用 Cloudflare Access（邮箱一次性验证码）保护，仓库保持私有。

- 生产地址：待首次部署后填写
- 需要仓库 Secrets：`CLOUDFLARE_API_TOKEN`、`CLOUDFLARE_ACCOUNT_ID`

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

页面包含真人照片、昵称和地点等个人内容。`robots.txt` 与 `_headers` 均设置了禁止抓取/收录；Cloudflare Access 拦截未登录访问，但任何收到验证码邮件的邮箱在白名单内时都能查看。
