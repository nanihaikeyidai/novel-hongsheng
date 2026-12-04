#!/usr/bin/env bash
# EP06 S16 v1｜本地梅林 0.5MP/Spark/DMaD。延续 S15 v6 冰锥打法的新片段。
# 承接：v6 结尾帕斯卡抬眼看天花板 -> 冰锥从顶板断开下坠。
# 口径：冰锥物理三段（垂直坠 -> 离地一米转90度 -> 贴地上方水平追击，沿用 v5b 已验证）；
#       三记格挡各不同（palm-face 拍散 / palm-edge 擦拨 / sidestep 让过，武戏模板）；
#       无台词（避免 G29 乱说话风险，绑 0 音频）。
# 图槽映射（--imgN ≠ <Picture N>，G05）：
#   --img1 -> <Picture 2> 车库 ; --img2 -> <Picture 3> 蓝隼 ; --img3 -> <Picture 1> 帕斯卡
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
  --prompt "$SEG/提示词/梅林_S16_v1_冰锥水平追击_三记电拳.txt" \
  --img1  "$PACK/ep06s01c_garage.png" \
  --img2  "$PACK/ep06s01c_lansun_clean.png" \
  --img3  "$SEG/帕斯卡_ref.png" \
  --tag S16_v1_local_meilin \
  --out "$SEG/视频草稿/EP06_S16_v1_本地_冰锥水平追击_三记电拳.mp4" \
  --no-sync
