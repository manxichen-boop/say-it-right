"""把原创像素格斗场景生成到 9 个词条的 demo.html（每个只带自己用到的帧，单文件、< 30KB）。
用法：python3 build.py [仓库路径]"""
import base64, io, json, re, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
REPO = Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parents[1])
M = json.loads((HERE / 'fighter.json').read_text())
SHEET = Image.open(HERE / 'fighter-yellow.png').convert('RGBA')
FW, FH = M['fw'], M['fh']
YEL = [(42,26,18),(122,67,16),(185,118,15),(239,176,28),(255,216,77),(255,242,168)]
PUR = [(23,18,46),(53,38,122),(86,66,173),(127,108,230),(169,155,251),(220,213,255)]
C = ['guard','jab','hook','straight','back','kick','roll','hurt']

# 每个词条：标题说明、动作、时间条。文字都是 [中文, English]
TERMS = {
'anticipation': dict(cap=['出拳前先把拳往后拉、身体压低。准备越明显，这一拳看起来越有力','Before the punch, the fist pulls back and the body sinks. A clearer wind-up makes the hit look stronger'], L=2000,
  p="[A(400,'hook')]", o="[A(910,'hurt')]", hits="[{t:910,m:'hook'}]",
  ph=[[400,870,'起手','Wind-up',1],[870,1020,'出招','Hit'],[1020,1370,'收招','Recovery']]),
'follow-through': dict(cap=['拳打中以后身体还会往前带一段，再慢慢收回来，动作才有重量','After the punch lands, the body carries on forward, then settles back. That is what gives it weight'], L=2100,
  p="[A(400,'straight')]", o="[A(750,'hurt')]", hits="[{t:750,m:'straight'}]",
  ph=[[400,690,'起手','Wind-up'],[690,810,'出招','Hit'],[810,1530,'收招','Follow-through',1]]),
'animation-cancel': dict(cap=['第一拳还没收完就接上第二拳。淡淡的影子，就是被取消掉的那段收招','The second punch starts before the first one finishes. The faint shadow is the recovery that got skipped'], L=2000,
  p="[A(400,'jab',0,3),A(610,'back',2,8)]", o="[A(540,'hurt',0,2,0,0,.95),A(710,'hurt',0,10,0,5),walk(1700,250,5,0)]", extra="ghost:A(610,'jab',4,6),",
  hits="[{t:540,m:'jab'},{t:710,m:'back',n:T('取消！','CANCEL!')}]",
  ph=[[400,540,'起手','Wind-up'],[540,610,'一','1'],[610,710,'取消','Cancel',1],[710,800,'二','2'],[800,1090,'收招','Recovery']]),
'hitbox': dict(cap=['红框打人，蓝框挨打。只有红框碰到蓝框，这一拳才算打中','Red deals damage, blue takes it. The punch only counts when red touches blue'], L=2000, extra="box:1,",
  p="[A(400,'jab',0,6,0,0,1.8)]", o="[A(652,'hurt')]", hits="[{t:652,m:'jab'}]",
  ph=[[400,652,'起手','Wind-up'],[652,886,'红框出现','Red box',1],[886,1102,'收招','Recovery']]),
'hitstop': dict(cap=['打中的一瞬间，两个人都停住 0.16 秒再继续，感觉就打得很实','On impact both fighters freeze for 0.16 s, then carry on. That tiny pause makes the hit feel solid'], L=1700, extra="stop:160,",
  p="[A(400,'jab')]", o="[A(540,'hurt')]", hits="[{t:540,m:'jab',big:1}]",
  ph=[[400,540,'起手','Wind-up'],[540,700,'顿帧','Freeze',1],[700,950,'收招','Recovery']]),
'knockback': dict(cap=['被打中的人整个往后滑出一段，再走回来。滑得越远，这一下显得越重','The one who gets hit slides backward, then walks back. The farther the slide, the heavier the hit feels'], L=2500,
  p="[A(400,'straight')]", o="[A(750,'hurt',0,6,0,30),A(1300,'hurt',7,10,30),walk(1800,600,30,0)]", hits="[{t:750,m:'straight',big:1}]",
  ph=[[400,750,'出招','Punch'],[750,1300,'被击退','Knocked back',1],[1300,2400,'站稳，走回原位','Steady up, walk back']]),
'combo': dict(cap=['刺拳、反手拳、高踢，一下接一下，对手还没缓过来，来不及还手','Jab, backhand, high kick: each hit lands before the opponent recovers, so there is no chance to fight back'], L=2600,
  p="[A(300,'jab',0,3),A(510,'back',2,4,0,5),A(700,'kick',1,10,5,14),walk(1800,500,14,0)]",
  o="[A(440,'hurt',0,2,0,0,.95),A(610,'hurt',0,3,0,5),A(870,'hurt',0,10,5,28),walk(1850,500,28,0)]",
  hits="[{t:440,m:'jab',n:'1 HIT'},{t:610,m:'back',n:'2 HIT'},{t:870,m:'kick',n:'3 HIT!',big:1}]",
  ph=[[300,510,'刺拳','Jab',1],[510,700,'反手','Back',1],[700,960,'高踢','Kick',1],[960,1430,'收招','Recovery']]),
'i-frames': dict(cap=['翻滚中半透明的那一段是无敌时间，拳头碰到身体也不算打中','While the roll turns see-through, nothing can hurt you: the punch passes right over'], L=2500, extra="inv:[540,870],",
  p="[A(400,'roll',0,10,0,10),walk(1800,400,10,0)]", o="[walk(0,1,10,10),A(350,'straight',0,6,10),A(850,'straight',10,13,10)]",
  hits="[{t:700,m:'straight',by:'o',miss:1,n:'MISS'}]",
  ph=[[400,540,'起手','Start'],[540,870,'无敌','Safe',1],[870,1210,'起身','Get up']]),
'parry': dict(cap=['对手的拳到的那一刻正好格开，对手失去平衡，趁机反打一拳','Knock the punch aside right as it arrives. The opponent loses balance, and you hit back'], L=2700, extra="stop:120,",
  p="[A(510,'back',0,5),A(870,'straight',2,13,0,7),walk(2100,350,7,0)]", o="[A(350,'straight',0,4),A(700,'hurt',1,5,0,6),A(1080,'hurt',0,10,6,22),walk(2100,450,22,0)]",
  hits="[{t:700,m:'back',parry:1,n:T('弹反！','PARRY!')},{t:1080,m:'straight',big:1}]",
  ph=[[350,700,'对手出拳','Attack'],[700,880,'弹反','Parry',1],[880,1190,'对手失衡','Stunned'],[1190,1900,'反击','Counter']]),
}

def frames_used(src):
    """从动作脚本里找出用到的帧：{动作: 最后一帧}（帧号从 0 连续保留，索引不用改）"""
    use = {'guard': (0, 5)}
    for clip, a, b in re.findall(r"A\(\d+,'(\w+)'(?:,(\d+),(\d+))?", src):
        a, b = int(a or 0), int(b) if b else len(M['clips'][clip]) - 1
        lo, hi = use.get(clip, (a, b)); use[clip] = (min(lo, a), max(hi, b))
    return use

def atlas(use):
    cells, clips = [], {}
    for c, (a, b) in use.items():
        ids = [0] * a
        for i in range(a, b + 1): ids.append(len(cells)); cells.append(M['clips'][c][i])
        clips[c] = ids
    cols = 8; rows = -(-len(cells) // cols)
    out = Image.new('P', (cols * FW, rows * FH), 0)
    lut = {(*c, 255): i + 1 for i, c in enumerate(YEL)}
    out.putpalette([0, 0, 0] + [v for c in YEL for v in c] + [0] * (768 - 21))
    for n, k in enumerate(cells):
        x, y = k % M['cols'] * FW, k // M['cols'] * FH
        cell = SHEET.crop((x, y, x + FW, y + FH)); im = Image.new('P', (FW, FH))
        im.putdata([lut.get(cell.getpixel((i % FW, i // FW)), 0) for i in range(FW * FH)])
        out.paste(im, (n % cols * FW, n // cols * FH))
    buf = io.BytesIO(); out.save(buf, 'PNG', bits=4, transparency=0, optimize=True)
    return clips, 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()

tpl = (HERE / 'runtime.html').read_text()
J = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
for slug, t in TERMS.items():
    src = t['p'] + t['o'] + t.get('extra', '')
    use = frames_used(src); clips, png = atlas(use)
    ph = '[' + ','.join(f"[{p[0]},{p[1]},T({J(p[2])},{J(p[3])}),{1 if len(p) > 4 else 0}]" for p in t['ph']) + ']'
    d = f"{{L:{t['L']},{t.get('extra','')}p:{t['p']},o:{t['o']},hits:{t['hits']},ph:{ph}}}"
    m = J({'clips': clips, 'ms': {c: M['ms'][c] for c in clips}})
    html = (tpl.replace('/*M*/0', m).replace('/*D*/0', d).replace('/*PNG*/', png).replace('/*PUR*/0', J(PUR))
            .replace('{{ZH}}', t['cap'][0]).replace('{{EN}}', t['cap'][1]))
    f = REPO / 'src/content/terms/game' / slug / 'demo.html'
    f.write_text(html); print(slug, sum(b - a + 1 for a, b in use.values()), '帧', len(html.encode()), 'B')
