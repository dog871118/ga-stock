#!/usr/bin/env python3
"""
天天STOCK v7.28 盤後預算快照產生器（給 GitHub Actions 排程執行）
在 GitHub Runner 上計算全市場重資料並輸出 JSON 到指定資料夾，再由 workflow 推到獨立 snapshots 分支。
不對外部網站發送任何 POST，只呼叫本機 Flask test_client 的唯讀 GET 端點。
"""
import argparse
import datetime
import json
import os
import sys
import time
import pytz

# 確保能 import api.index，且計算時停用遠端快照讀取，一律算最新即時資料
os.environ['SNAPSHOT_DISABLE'] = '1'
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from api import index as app_mod  # noqa: E402


def poll_get(client, path, timeout_sec=600, poll_interval=2.0):
    t0 = time.time()
    sep = '&' if '?' in path else '?'
    first_url = f'{path}{sep}refresh=1'
    url = first_url
    while time.time() - t0 < timeout_sec:
        resp = client.get(url)
        data = resp.get_json(silent=True) or {}
        state = data.get('state') or data.get('status') or ''
        if state == 'running':
            done = data.get('done', 0)
            total = data.get('total', 0)
            stage = data.get('stage', '')
            print(f'  [running] {path}: {stage} {done}/{total} ({int(time.time()-t0)}s)', flush=True)
            url = path  # 後續輪詢不再帶 refresh=1
            time.sleep(poll_interval)
            continue
        return resp.status_code, data, round(time.time() - t0, 2)
    return 504, {'ok': False, 'error': f'timeout after {timeout_sec}s'}, round(time.time() - t0, 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='snapshots_out', help='Output directory for snapshot JSON files')
    ap.add_argument('--only', default='', help='Optional comma-separated keys to build (for testing)')
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    tz_tw = pytz.timezone('Asia/Taipei')
    client = app_mod.app.test_client()

    # 順序經過設計：先跑 market-buy-table 建立 _RS_FRAMES_CACHE（含官方當日收盤補齊），
    # 接著 rs-radar / rebound-radar / ignition-radar 會直接重用記憶體日線，大幅縮短總耗時！
    jobs = [
        ('market-calc', '/api/market-calc', 180),
        ('market-buy-table', '/api/market-buy-table', 600),
        ('rs-radar', '/api/rs-radar', 600),
        ('rebound-radar', '/api/rebound-radar', 600),
        ('ignition-radar', '/api/ignition-radar', 600),
        ('double-bottom', '/api/double-bottom', 600),
        ('futures-light-MTX', '/api/futures-light?symbol=MTX', 180),
        ('futures-light-TMF', '/api/futures-light?symbol=TMF', 180),
        ('futures-light-NYF', '/api/futures-light?symbol=NYF', 180),
    ]
    if args.only:
        allow = {x.strip() for x in args.only.split(',') if x.strip()}
        jobs = [j for j in jobs if j[0] in allow]

    manifest_files = {}
    ok_count = 0
    for key, path, tmo in jobs:
        print(f'==> Building snapshot [{key}] via GET {path} ...', flush=True)
        try:
            status, data, elapsed = poll_get(client, path, timeout_sec=tmo)
            if status == 200 and isinstance(data, dict) and data.get('ok'):
                now_ts = time.time()
                now_tw = datetime.datetime.now(tz_tw)
                fname = f'{key}.json'
                fpath = os.path.join(args.out, fname)
                with open(fpath, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False)
                size_kb = round(os.path.getsize(fpath) / 1024, 1)
                manifest_files[key] = {
                    'file': fname,
                    'generated_at_ts': now_ts,
                    'generated_at_tw': now_tw.strftime('%Y-%m-%d %H:%M'),
                    'hhmm': now_tw.strftime('%H:%M'),
                    'elapsed_sec': elapsed,
                    'size_kb': size_kb,
                }
                ok_count += 1
                print(f'  [OK] {key} -> {fname} ({size_kb} KB, {elapsed}s)', flush=True)
            else:
                print(f'  [WARN] {key} failed: status={status} err={data.get("error")}', flush=True)
        except Exception as ex:
            print(f'  [ERROR] {key} exception: {ex}', flush=True)

    now_ts = time.time()
    now_tw = datetime.datetime.now(tz_tw)
    manifest = {
        'version': 'v7.28',
        'generated_at_ts': now_ts,
        'generated_at_tw': now_tw.strftime('%Y-%m-%d %H:%M'),
        'hhmm': now_tw.strftime('%H:%M'),
        'ok_count': ok_count,
        'total_jobs': len(jobs),
        'files': manifest_files,
    }
    with open(os.path.join(args.out, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f'==> Done: {ok_count}/{len(jobs)} snapshots built at {manifest["generated_at_tw"]} (Taipei).', flush=True)
    if ok_count == 0:
        sys.exit(1)


if __name__ == '__main__':
    main()
