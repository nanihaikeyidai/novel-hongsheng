import json,pathlib
root=pathlib.Path(r'D:\HermesWorkspace\ai小说\红绳\05-workflow\ep06')
out=root/'剪辑预览_20261129'; archive=root/'视频归档'
data=json.loads((out/'语音识别.json').read_text(encoding='utf-8'))
def find(pattern):
    files=list(archive.glob(pattern))
    assert len(files)==1,(pattern,files)
    return files[0]
items=[('EP06_6-1a*.mp4',0,12.8),('6-2.mp4',0,8.7),('6-2a.mp4',0,11.0),('6-3.mp4',0,8.2),('EP06_S05_v6*.mp4',0,15.0),('EP06_S06_v7*.mp4',0,15.0),('EP06_S07_v5*.mp4',0,13.0),('EP06_S08_v3*.mp4',0,16.65),('EP06_S09_v4*.mp4',0,13.8),('EP06_S09-S10*.mp4',0,15.0),('EP06_S11_v1*.mp4',0,15.0),('片段12a*.mp4',0,15.0),('EP06_S12b_v3*.mp4',1,15.0),('EP06_S12c.mp4',0,15.0),('EP06_S13_v2*.mp4',0,15.0)]
replacements={'我幫你':'我帮你','笨蛋 你想死嗎':'笨蛋，你想死吗','安娜,好久不見,讓我看看你變強了沒有?':'安娜，好久不见，让我看看你变强了没有','赤铜看来是稀有的邪悉异能者 有意思':'赤瞳，看来是稀有的血系异能者，有意思','多年不見 伸手便熟練了':'多年不见，身手变熟练了','少廢話':'少废话','投降吧,我不想欺負小孩,就這點程度是傷不到我的':'投降吧，我不想欺负小孩，就这点程度是伤不到我的','小看我可會吃虧的':'小看我可是会吃亏的','二階異能':'二阶异能','讓我看看是什麼招式':'让我看看是什么招式','結束了':'结束了','你怎麼會在這裏':'你怎么会在这里','看來雷老闆算到了':'看来雷老板算到了','果然恩帝想利用那小子釣魚':'果然 ND 想利用那小子钓鱼','你帶那小子回去':'你带那小子回去','这么快的元素变化,看来又是流戏艺能者':'这么快的元素变化，看来又是……异能者','什么戏不重要,优雅的战斗才是重点':'什么系不重要，优雅的战斗才是重点'}
def stamp(v):
    v=max(0,round(v*1000)); h,v=divmod(v,3600000);m,v=divmod(v,60000);s,ms=divmod(v,1000); return f'{h:02}:{m:02}:{s:02},{ms:03}'
clips=[];cues=[];offset=0
for pat,start,end in items:
    p=find(pat); clips.append({'src':str(p),'in':start,'out':end})
    segs=data[p.name]['segments']
    if p.name.startswith('片段12a'): segs=[{'start':12.8,'end':14.8,'text':'防得不错'}]
    for seg in segs:
        a,b=seg['start'],seg['end']; t=seg['text'].strip()
        if t=='二階異能': b=4.0
        if a < start or b > end+0.08 or not t or t.startswith('赤铜看来') or t.startswith('这么快的元素变化'): continue
        cues.append((offset+a-start,offset+min(b,end)-start,replacements.get(t,t)))
    offset+=end-start
srt='\n\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{t}' for i,(a,b,t) in enumerate(cues,1))+'\n'
(out/'EP06_字幕_预览.srt').write_text(srt,encoding='utf-8')
proj={'output':str(out/'红绳_EP06_归档剪辑_字幕预览.mp4'),'frame':{'width':960,'height':540,'fps':24},'clips':clips,'transition':{'type':'none','duration':0},'captions':{'srt':str(out/'EP06_字幕_预览.srt'),'position':'bottom','size':26}}
(out/'EP06_剪辑项目.json').write_text(json.dumps(proj,ensure_ascii=False,indent=2),encoding='utf-8')
print('clips',len(clips),'seconds',offset,'cues',len(cues))

