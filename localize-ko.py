import pathlib, sys

def ed(path, pairs):
    p = pathlib.Path(path); s = p.read_text(encoding='utf-8'); n0 = 0
    for old, new in pairs:
        c = s.count(old)
        if c == 0:
            if new in s: continue
            print('!! missing', path, old[:70]); sys.exit(1)
        s = s.replace(old, new); n0 += c
    p.write_text(s, encoding='utf-8'); print('ok', path, n0)

ed('src/ui/ui.js', [
    # font stack: Chinese serif -> Korean serif
    ('font-family:"Noto Serif TC","Songti TC","PMingLiU",serif', 'font-family:"Noto Serif KR","Noto Serif TC","Songti TC",serif'),
    ('system-ui,"Noto Sans TC",sans-serif', 'system-ui,"Noto Sans KR",sans-serif'),
    # keys
    ("look: '移動滑鼠', move: 'W', hook: '按住 左鍵', hook2: '左鍵 或 右鍵', release: '放開 滑鼠鍵', reel: '按住 Shift', jump: '空白鍵'",
     "look: '마우스 움직이기', move: 'W', hook: '왼쪽 버튼 누르기', hook2: '왼쪽 또는 오른쪽 버튼', release: '버튼 떼기', reel: 'Shift 누르기', jump: '스페이스'"),
    ("look: '右搖桿', move: '左搖桿', hook: '按住 LT', hook2: 'LT 或 RT', release: '放開 LT', reel: '按住 RB', jump: 'A'",
     "look: '오른쪽 스틱', move: '왼쪽 스틱', hook: 'LT 누르기', hook2: 'LT 또는 RT', release: 'LT 떼기', reel: 'RB 누르기', jump: 'A'"),
    ("look: '滑動右半邊', move: '左半邊往前推', hook: '按住「鉤」', release: '放開「鉤」', reel: '按住「收」', jump: '「跳」'",
     "look: '오른쪽 화면 밀기', move: '왼쪽 화면 앞으로', hook: '「걸기」 누르기', release: '「걸기」 떼기', reel: '「당기기」 누르기', jump: '「점프」'"),
    ("kbm: 'W A S D 移動　空白鍵／Shift 升降　滾輪 遠近　左鍵 存檔　P 離開'",
     "kbm: 'W A S D 이동　스페이스／Shift 오르내리기　휠 거리　왼쪽 버튼 저장　P 나가기'"),
    ("pad: '左搖桿 移動　RB／LB 升降　LT／RT 遠近　A 存檔　B 離開'",
     "pad: '왼쪽 스틱 이동　RB／LB 오르내리기　LT／RT 거리　A 저장　B 나가기'"),
    ("touch: '單指轉頭　兩指縮放、平移'", "touch: '한 손가락 시점　두 손가락 확대·이동'"),
    ("HOW = { kbm: ['左鍵／右鍵', 'W A S D', 'Shift', '空白鍵', 'R'], pad: ['LT／RT', '左搖桿', 'RB', 'A', 'Y'], touch: ['鉤', '左半邊', '收', '跳', '右上角暫停'] }",
     "HOW = { kbm: ['왼쪽／오른쪽 버튼', 'W A S D', 'Shift', '스페이스', 'R'], pad: ['LT／RT', '왼쪽 스틱', 'RB', 'A', 'Y'], touch: ['걸기', '왼쪽 화면', '당기기', '점프', '오른쪽 위 일시정지'] }"),
    # title + menu + pause + photo
    ('<h1>攀雲檜</h1>', '<h1>구름 오르는 잣나무</h1>'),
    ('<button data-m=story>上山</button><button data-m=time>計時</button><button data-m=free>自在盪</button><button data-u=how>怎麼玩</button><button data-u=guide>新手引導</button>',
     '<button data-m=story>등반</button><button data-m=time>기록 도전</button><button data-m=free>자유 그네</button><button data-u=how>조작법</button><button data-u=guide>초보 안내</button>'),
    ('<button data-p=go>繼續</button><button data-p=check>回到上一處</button><button data-p=photo>拍照</button><button data-u=how>怎麼玩</button><button data-p=restart>重來</button>',
     '<button data-p=go>계속</button><button data-p=check>직전 지점으로</button><button data-p=photo>사진</button><button data-u=how>조작법</button><button data-p=restart>다시</button>'),
    ('<button data-p=title>回到標題</button>', '<button data-p=title>타이틀로</button>'),
    ('<button data-ph=save>存檔</button><button data-ph=exit>離開</button>', '<button data-ph=save>저장</button><button data-ph=exit>나가기</button>'),
    ('<div id=touch><div id=t-hook>鉤</div><div id=t-jump>跳</div><div id=t-reel>收</div>',
     '<div id=touch><div id=t-hook>걸기</div><div id=t-jump>점프</div><div id=t-reel>당기기</div>'),
    # gauge zone names + mother tree counter + clock
    ("sim.p.y < 45 ? '林下' : sim.p.y < 115 ? '樹冠' : sim.p.y < 210 ? '雲海' : sim.p.y < 575 ? '雲上' : '停泊環'",
     "sim.p.y < 45 ? '숲 아래' : sim.p.y < 115 ? '수관' : sim.p.y < 210 ? '운해' : sim.p.y < 575 ? '구름 위' : '정박 고리'"),
    ("const b = `母樹 ${sim.woke}／4`", "const b = `모수 ${sim.woke}／4`"),
    ("`<small>最佳 ${fmt(o.best)}</small>`", "`<small>최고 ${fmt(o.best)}</small>`"),
    ("${g <= 0 ? '快' : '慢'} ${Math.abs(g).toFixed(1)} 秒", "${g <= 0 ? '빠름' : '느림'} ${Math.abs(g).toFixed(1)}초"),
    # how-to panel
    ('`<b>目標</b><span>把種子種到塔頂。沿路喚醒母樹，森林會跟著長上塔</span><b>${k[0]}</b><span>按住：射繩鉤住。放開：飛出去，往上盪時放最遠</span><b>${k[1]}</b><span>擺腿加速、轉向；鏡頭中央就是瞄準</span><b>${k[2]}</b><span>收繩往上，收到底會自己翻上去</span><b>${k[3]}</b><span>跳、蹬開樹幹、從繩上躍出</span><b>樹</b><span>到處都能鉤；細枝拉彎了再放手，會彈得更遠；灰白的枯枝會斷</span><b>塔</b><span>只能鉤導軌、圓環、支臂；鉤導軌再收繩會滑上去。白條滿了會被趕走，躲到樹下就會消</span><b>${k[4]}</b><span>回到上一棵母樹</span><p>點一下關閉</p>`',
     '`<b>목표</b><span>탑 꼭대기에 씨앗을 심으세요. 길을 따라 모수를 깨우면 숲이 탑을 타고 자랍니다</span><b>${k[0]}</b><span>누르기: 줄을 쏘아 걸기. 떼기: 날아가기, 위로 오를 때 떼면 가장 멀리 갑니다</span><b>${k[1]}</b><span>다리를 흔들어 가속·방향 전환, 화면 중앙이 조준점</span><b>${k[2]}</b><span>줄을 당겨 올라가고, 끝까지 당기면 스스로 올라섭니다</span><b>${k[3]}</b><span>점프, 나무줄기 차고 나가기, 줄에서 뛰어나오기</span><b>나무</b><span>어디든 걸 수 있습니다. 가는 가지를 휘었다가 놓으면 더 멀리 튕깁니다. 회백색 마른 가지는 부러집니다</span><b>탑</b><span>레일·고리·지지대에만 걸립니다. 레일에 걸고 당기면 미끄러져 올라갑니다. 경계가 가득 차면 쫓겨나고, 나무 아래로 숨으면 풀립니다</span><b>${k[4]}</b><span>이전 모수로 돌아가기</span><p>한 번 누르면 닫힙니다</p>`'),
    ('content:"　開"', 'content:"　켜짐"'),
    ('content:"　關"', 'content:"　꺼짐"'),
])

ed('src/guide.js', [
    ("look: { t: '把畫面中央對準亮光'", "look: { t: '화면 중앙을 빛에 맞추세요'"),
    ("face: { t: '把畫面轉向葉子標記'", "face: { t: '화면을 잎 표시 쪽으로 돌리세요'"),
    ("move: { t: '往亮光走近一點'", "move: { t: '빛 쪽으로 조금 가까이'"),
    ("hook: { t: '圈套住亮光了，按住不放'", "hook: { t: '빛에 조준이 걸렸어요. 누르고 있으세요'"),
    ("swing: { t: '別放開，往前盪'", "swing: { t: '놓지 말고 앞으로 그네타세요'"),
    ("release: { t: '往上盪了，放開！'", "release: { t: '올라갔어요, 놓으세요!'"),
    ("again: { t: '在空中鉤住下一個亮光'", "again: { t: '공중에서 다음 빛을 거세요'"),
    ("reel: { t: '按著繩子，再按住收繩往上'", "reel: { t: '줄을 건 채로 당기기를 눌러 올라가세요'"),
    ("kick: { t: '蹬開樹幹'", "kick: { t: '나무줄기를 차고 나가세요'"),
    ("let: { t: '到了，放開繩子'", "let: { t: '도착했어요, 줄을 놓으세요'"),
    ("up: { t: '按住收繩，爬回上面'", "up: { t: '당기기를 눌러 위로 올라가세요'"),
    ("drop: { t: '跳開，換個地方鉤'", "drop: { t: '뛰어 나가 다른 곳에 거세요'"),
    ("free: { t: '繩子卡住了，放開重來'", "free: { t: '줄이 걸렸어요. 놓고 다시 하세요'"),
    ("mother: { t: '走到母樹旁，喚醒它'", "mother: { t: '모수 옆으로 가서 깨우세요'"),
    ("plant: { t: '走進光環，種下種子'", "plant: { t: '빛 고리 안으로 들어가 씨앗을 심으세요'"),
    ("rail: { t: '按住收繩，沿導軌滑上去'", "rail: { t: '당기기를 눌러 레일을 타고 올라가세요'"),
    ("tree: { t: '躲到樹下，白條會退'", "tree: { t: '나무 아래로 숨으면 경계가 풀려요'"),
    ("stay: { t: '躲好了，等白條退掉'", "stay: { t: '숨었어요. 경계가 풀릴 때까지 기다리세요'"),
    ("pod: { t: '貨艙可以搭：鉤住它，收繩站上去'", "pod: { t: '화물 포드에 탈 수 있어요: 걸고 당겨 올라가세요'"),
    ("hide: { t: '白條滿了會被趕下去；樹下、枝葉裡看不見你'", "hide: { t: '경계가 가득 차면 끌려갑니다. 나무 아래·잎 속에서는 보이지 않아요'"),
    ("dead: { t: '灰白的枯枝會斷，快換一根'", "dead: { t: '회백색 마른 가지는 부러집니다. 빨리 옮기세요'"),
    ("wake: { t: '母樹醒了，森林長上塔；繼續跟著亮光'", "wake: { t: '모수가 깨어나 숲이 탑을 타고 자랍니다. 계속 빛을 따라가세요'"),
    ("const WHY = { slip: '塔的陶瓷太滑，要鉤導軌、圓環或支臂', far: '太遠了，繩子只有 50 公尺', blocked: '中間被擋住了，換個角度', none: '那裡沒有可以鉤的東西', reel: '要先鉤住，才能收繩', heavy: '盪得太快，收不動；別推方向，會慢下來', jam: '繩子繞住枝幹了，放開再鉤', end: '繩子收到底了，放開再鉤高一點', jump: '人在空中沒有地方可以蹬，先鉤住', edge: '霧太濃走不出去，回頭往塔走', cut: '巡檢機剪斷了繩子', grab: '被巡檢機送下去了', blow: '被巡檢機吹開了', break: '枝條斷了', rescue: '繩子自動接住你了，對準下一個再鉤', back: '種子把你帶回上一棵母樹', home: '種子把你帶回剛才的落腳處' }",
     "const WHY = { slip: '탑의 도자기는 미끄러워요. 레일·고리·지지대에 거세요', far: '너무 멉니다. 줄은 50m까지예요', blocked: '중간이 가려졌어요. 각도를 바꾸세요', none: '거기엔 걸 대상이 없어요', reel: '먼저 걸어야 당길 수 있어요', heavy: '너무 빨리 흔들려 당길 수 없어요. 방향을 밀지 마세요', jam: '줄이 가지에 감겼어요. 놓고 다시 거세요', end: '줄을 끝까지 당겼어요. 놓고 더 높이 거세요', jump: '공중에서는 딛을 곳이 없어요. 먼저 거세요', edge: '안개가 짙어 나갈 수 없어요. 탑 쪽으로 돌아가세요', cut: '순찰기가 줄을 끊었어요', grab: '순찰기에 끌려 내려갔어요', blow: '순찰기 바람에 밀려났어요', break: '가지가 부러졌어요', rescue: '줄이 자동으로 붙잡았어요. 다음 빛을 겨냥하세요', back: '씨앗이 이전 모수로 데려갔어요', home: '씨앗이 방금 있던 자리로 데려갔어요' }"),
    ("label: '母樹' }", "label: '모수' }"),
    ("end: true, label: '塔頂' }", "end: true, label: '탑 꼭대기' }"),
    ("hide: true, label: '樹下'", "hide: true, label: '나무 아래'"),
])

ed('src/main.js', [
    ("ui.intro('把種子種到塔頂', guide.on ? '跟著亮光，在樹與塔之間往上盪' : '沿路喚醒母樹', 4.6)",
     "ui.intro('탑 꼭대기에 씨앗을 심으세요', guide.on ? '빛을 따라 나무와 탑 사이를 오르세요' : '길을 따라 모수를 깨우세요', 4.6)"),
    ("ui.intro('把種子種到塔頂', guide.on ? '跟著亮光，在樹與塔之間往上盪' : '沿路喚醒母樹', skip ? 3.6 : 2.6)",
     "ui.intro('탑 꼭대기에 씨앗을 심으세요', guide.on ? '빛을 따라 나무와 탑 사이를 오르세요' : '길을 따라 모수를 깨우세요', skip ? 3.6 : 2.6)"),
    ("ui.end(sim.finished === 'forest' ? '森林接著長上去' : '一株小苗', sim.finished === 'forest' ? `用時 ${fmt(sim.clock)}` : `用時 ${fmt(sim.clock)}　喚醒三棵母樹，森林會長得更高`)",
     "ui.end(sim.finished === 'forest' ? '숲이 이어서 자라납니다' : '어린 묘목 하나', sim.finished === 'forest' ? `기록 ${fmt(sim.clock)}` : `기록 ${fmt(sim.clock)}　모수 세 그루를 깨우면 숲이 더 높이 자랍니다`)"),
    ("ui.endHint({ kbm: '按任意鍵回到標題', pad: '按 A 回到標題', touch: '點一下回到標題' }[input.device])",
     "ui.endHint({ kbm: '아무 키나 누르면 타이틀로', pad: 'A를 누르면 타이틀로', touch: '한 번 누르면 타이틀로' }[input.device])"),
    ("'音量　' + { 1: '大', 0.6: '中', 0.3: '小', 0: '關' }[v]", "'음량　' + { 1: '크게', 0.6: '중간', 0.3: '작게', 0: '끔' }[v]"),
    ("'靈敏度　' + { 1: '中', 1.5: '快', 0.65: '慢' }[k]", "'감도　' + { 1: '보통', 1.5: '빠르게', 0.65: '느리게' }[k]"),
    ("{ high: '畫質　高', mid: '畫質　中', low: '畫質　低' }[tier]", "{ high: '화질　높음', mid: '화질　중간', low: '화질　낮음' }[tier]"),
])

ed('index.html', [
    ('<html lang="zh-Hant-TW">', '<html lang="ko">'),
    ('<title>攀雲檜</title>', '<title>구름 오르는 잣나무</title>'),
])
print('done')
