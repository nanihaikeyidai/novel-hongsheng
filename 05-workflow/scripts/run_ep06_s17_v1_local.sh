#!/usr/bin/env bash
# EP06 S17 v1｜本地梅林 0.5MP/Spark/DMaD。蓝隼正面台词 + 二阶狂雷蓄力大招。
# 承接：S16 冰锥对战后，蓝隼收手正面开口。
# 台词（G29 四层锁，结构归位 detailed_description / 秒数锁 / 说完闭嘴 / 空窗表演填）：
#   Line1 "看来只用一阶异能是无法赢你了" 14字 ~2.0s (0.3->2.3s)
#   >=0.7s TOTAL SILENCE 2.3-3.6s
#   Line2 "二阶异能，狂雷" 6字 ~1.2s (3.6->4.8s)
#   各句说完 LIPS LOCK，~4.8s 后 ZERO speech 到片尾
# 画面禁字幕靠强制声明，绝不删 <d> 台词。
# 图槽映射（--imgN ≠ <Picture N>，G05）：
#   --img1 -> <Picture 2> 车库 ; --img2 -> <Picture 3> 蓝隼
set -euo pipefail
ROOT="/d/HermesWorkspace/ai小说/红绳"
SEG="$ROOT/05-workflow/ep06/全本批量_梅林"
SCRIPTS="$ROOT/05-workflow/scripts"
PACK="$ROOT/05-workflow/ep06/6-1a_跳车掀车/上传包_云端"

if ! curl -s --max-time 5 http://127.0.0.1:8188/system_stats >/dev/null 2>&1; then
  echo "ABORT: ComfyUI 127.0.0.1:8188 未运行，请用绘世启动器自行启动。" >&2
  exit 9
fi

cd "$SCRIPTS"
python -u run_local_meilin.py \
  --prompt "$SEG/提示词/梅林_S17_v1_二阶狂雷_蓝隼正面台词.txt" \
  --img1  "$PACK/ep06s01c_garage.png" \
  --img2  "$PACK/ep06s01c_lansun_clean.png" \
  --audio1 "$ROOT/05-workflow/归档素材/人物参考音色/蓝隼.wav" \
  --tag S17_v1_local_meilin \
  --out "$SEG/视频草稿/EP06_S17_v1_本地_二阶狂雷_蓝隼正面台词.mp4" \
  --no-sync
