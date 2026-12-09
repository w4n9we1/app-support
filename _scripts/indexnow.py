#!/usr/bin/env python3
"""IndexNow 提交：把 lababacy.com 的 URL 推给 Bing / Yandex / Seznam 等参与方。

用法：
  python3 _scripts/indexnow.py                      # 提交 sitemap 全部 URL
  python3 _scripts/indexnow.py --prefix /formats/ /guides/   # 只提交指定前缀
  python3 _scripts/indexnow.py --limit 100           # 每次最多 100 条（单次上限 10000）
  python3 _scripts/indexnow.py --dry-run            # 只打印不提交

返回码：200/202 = 已接受；400 = key 或格式错误；403 = key 校验失败（key 文件未生效）；
422 = URL 不属于该 host 或 key 不匹配；429 = 请求过快。

注意：key 文件必须已部署到 https://<host>/<key>.txt 且内容与该 key 完全一致，否则必然 403。
"""
import argparse
import json
import os
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = os.path.join(ROOT, '_scripts', 'indexnow.json')
SITEMAP = 'https://lababacy.com/sitemap.xml'


def load_conf():
    with open(CONF, encoding='utf-8') as f:
        return json.load(f)


def fetch_sitemap(url=SITEMAP):
    req = urllib.request.Request(url, headers={'User-Agent': 'indexnow-submitter/1.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode('utf-8', 'replace')
    urls, buf = [], ''
    while '<loc>' in body:
        i = body.index('<loc>') + 5
        j = body.index('</loc>', i)
        urls.append(body[i:j].strip())
        body = body[j:]
    return urls


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prefix', nargs='*', default=None, help='只提交这些路径前缀的 URL')
    ap.add_argument('--limit', type=int, default=10000)
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--sitemap', default=SITEMAP)
    a = ap.parse_args()

    conf = load_conf()
    urls = fetch_sitemap(a.sitemap)
    if a.prefix:
        urls = [u for u in urls if any(p in u for p in a.prefix)]
    urls = urls[:a.limit]
    if not urls:
        print('没有匹配的 URL，未提交。')
        return 0
    payload = {
        'host': conf['host'],
        'key': conf['key'],
        'keyLocation': conf['keyLocation'],
        'urlList': urls,
    }
    print('待提交 %d 条（host=%s）：' % (len(urls), conf['host']))
    for u in urls[:10]:
        print('  ', u)
    if len(urls) > 10:
        print('   … 另 %d 条' % (len(urls) - 10))
    if a.dry_run:
        print('dry-run，未提交。')
        return 0

    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(
        conf['endpoint'], data=data,
        headers={'Content-Type': 'application/json; charset=utf-8',
                 'User-Agent': 'indexnow-submitter/1.0'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print('HTTP %s — 已接受' % r.status)
            return 0
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', 'replace')[:300]
        print('HTTP %s — %s' % (e.code, body))
        hint = {400: 'key 或请求格式错误', 403: 'key 校验失败：确认 key 文件已上线且内容一致',
                422: 'host 与 URL 不匹配，或 key 不匹配', 429: '请求过快，稍后重试'}
        if e.code in hint:
            print('提示：' + hint[e.code])
        return 1
    except Exception as e:  # noqa: BLE001
        print('提交失败：%s' % e)
        return 1


if __name__ == '__main__':
    sys.exit(main())
