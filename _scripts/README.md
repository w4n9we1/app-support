# IndexNow 说明（目录以 `_` 开头，Jekyll 不会发布本目录）

## 这是什么

IndexNow 是让搜索引擎「立刻知道某页更新/新增」的推送协议，Bing / Yandex / Seznam / Naver 等参与方共用同一个端点。
lababacy.com 已在 2026-12-10 接入。

## 三个组成部分

| 组成 | 位置 | 说明 |
|---|---|---|
| key 文件 | 仓库根 `<key>.txt` | **必须公开可访问**：`https://lababacy.com/<key>.txt`，内容必须与 key 逐字一致。它是「域名归属证明」，不是密码。 |
| 配置 | `_scripts/indexnow.json` | host / key / keyLocation / endpoint |
| 提交脚本 | `_scripts/indexnow.py` | 从线上 sitemap 取 URL，按前缀过滤后推送 |

## 常用命令

```bash
cd ~/code/app-support

# 只看看会推哪些，不真推
python3 _scripts/indexnow.py --prefix /formats/ /guides/ /databaseviewer/ --dry-run

# 推 Database Viewer 全集群
python3 _scripts/indexnow.py --prefix /formats/ /guides/ /databaseviewer/

# 推 winmail 全集群
python3 _scripts/indexnow.py --prefix /winmail/

# 新页上线后只推这一页
python3 _scripts/indexnow.py --prefix /guides/what-is-a-dbf-file/
```

返回码：`200` / `202` 已接受；`400` 请求格式错；`403` key 校验失败（key 文件没上线或内容不一致）；`422` host 或 key 不匹配；`429` 请求过快。

## key 丢了要紧吗

**不要紧，也不怕泄露**（它本来就公开在站根）。三种情况：

1. **本地副本丢了**：`git` 里有，`git log -- 78d1d50f....txt` 或直接看仓库根即可。
2. **想换一把**：在仓库根新建 `<新key>.txt`，把 key 写进去；删掉旧文件；改 `_scripts/indexnow.json` 的 `key` 与 `keyLocation`；commit + push；等 Pages 构建后用 `--dry-run` 之外的命令推一次验证 200/202。
3. **key 文件被误删或改名**：推送会返回 `403`，脚本会明确提示，页面本身不受影响。修好文件即可，不需要重新注册任何东西。

## 注意

- key 文件是根目录普通 `.txt`，不要加进 `.gitignore`，不要放到 `_` 开头的目录（那样不会被发布）。
- 站点 sitemap 由 `jekyll-sitemap` 生成，`lastmod` 取文件时间；页面改了内容但文件时间没变时，IndexNow 推了也只是「重新通知一次」，不会误伤。
