#!/usr/bin/env python3
"""只续轮询 S17 v1 的 prompt_id，查 history 取产物；绝不二次提交（G09）。
增强：等待时周期性打印 ComfyUI 日志末尾，及时发现 Spark 死锁（日志停更+GPU 低功）。"""
import json, time, shutil, sys
from pathlib import Path
import urllib.request

PID = "2f1ac399-0a38-4d57-968a-15fa779d42ee"
BASE = "http://127.0.0.1:8188"
OUT = Path(r"D:\HermesWorkspace\ai小说\红绳\05-workflow\ep06\全本批量_梅林\视频草稿\EP06_S17_v1_本地_二阶狂雷_蓝隼正面台词.mp4")
SRC = Path(r"F:\Work-Fisher纯净包2026.8.7\ComfyUI\output\S17_v1_local_meilin_00001-audio.mp4")
LOG = Path(r"F:\Work-Fisher纯净包2026.8.7\ComfyUI\user\comfyui_8188.log")

def get_history():
    try:
        with urllib.request.urlopen(f"{BASE}/history/{PID}", timeout=10) as r:
            return json.load(r)
    except Exception:
        return {}

def log_tail(n=4):
    try:
        lines = LOG.read_text(encoding="utf-8", errors="ignore").splitlines()
        return " | ".join(lines[-n:])[-400:]
    except Exception:
        return "(no log)"

for i in range(90):
    h = get_history()
    if h:
        for pid, v in h.items():
            st = v.get("status", {})
            print(f"DONE status={st.get('status_str')} completed={st.get('completed')}", flush=True)
            for nid, o in v.get("outputs", {}).items():
                for key in ("gifs", "videos", "images"):
                    for it in (o.get(key) or []):
                        print("  output:", it.get("filename"), flush=True)
        if SRC.exists():
            shutil.copy2(SRC, OUT)
            print(f"COPIED {OUT} {OUT.stat().st_size} bytes", flush=True)
        else:
            # 输出文件名可能不同，列出 output 目录最新的 mp4
            od = Path(r"F:\Work-Fisher纯净包2026.8.7\ComfyUI\output")
            cands = sorted(od.glob("*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)[:5]
            print(f"WARN: expected {SRC.name} not found. Latest mp4:", flush=True)
            for c in cands:
                print(f"   {c.name} {c.stat().st_mtime}", flush=True)
        sys.exit(0)
    if i % 3 == 0:
        print(f"[{i+1}] running... log: {log_tail()}", flush=True)
    else:
        print(f"[{i+1}] still running...", flush=True)
    time.sleep(10)

print("TIMEOUT after 900s, still running", flush=True)
sys.exit(1)
