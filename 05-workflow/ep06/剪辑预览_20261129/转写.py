import json, pathlib
from faster_whisper import WhisperModel
root = pathlib.Path(r'D:\HermesWorkspace\ai小说\红绳\05-workflow\ep06')
model = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=8)
results = {}
for p in sorted((root / '视频归档').glob('*.mp4')):
    try:
        segs, info = model.transcribe(str(p), beam_size=3, vad_filter=True)
        rows = [{'start':s.start,'end':s.end,'text':s.text,'avg_logprob':s.avg_logprob,'no_speech_prob':s.no_speech_prob} for s in segs]
        results[p.name] = {'language':info.language,'probability':info.language_probability,'segments':rows}
        print(p.name, info.language, json.dumps(rows,ensure_ascii=False), flush=True)
        (root / '剪辑预览_20261129' / '语音识别.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
    except Exception as e:
        print(p.name,repr(e),flush=True)
