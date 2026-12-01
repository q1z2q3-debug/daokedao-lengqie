# -*- coding: utf-8 -*-
"""楞伽经 图二·义理图 第一批（藏识海／一泥聚／宗说二门）。

画具取自 runze-daokedao-yili-fig skill 的 figkit；输出到本库 scripts/fig/。
版面常量（760×540、正文区 86–430、结论 y444/470）由 figkit 固定，勿改。
"""
import sys, pathlib

SKILL = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SKILL)
from figkit import Fig, P, INK, OCH, BR, LINE, LG  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent / "fig"


def fig_haishang():
    f = Fig("藏识海 · 转识浪", "lc3-haishang")
    # 藏识海横带（真相不灭）
    f.rect(150, 252, 460, 56, BR, P, 1.2)
    f.t(380, 286, "藏识海 · 真相不灭", 13, INK)
    # 三枚浪头起于带缘，不离海
    for x in (238, 380, 522):
        f.path(f"M {x-26},252 Q {x},216 {x+26},252", BR, P, 1.2)
    for x in (238, 380, 522):
        f.t(x, 206, "转识浪", 10, LG)
    f.t(380, 356, "浪起不离海，海泯浪相；非一非异，各就缘起功用分齐", 11, BR)
    f.concl("藏识转识不一不异：浪相是转，湿性是藏")
    return f.save(str(OUT))


def fig_niju():
    f = Fig("一泥聚作种种器", "lc4-niju")
    # 左：一泥聚（一源）
    f.rect(118, 214, 96, 96, BR, P, 1.2)
    f.t(166, 258, "一泥聚", 13, INK)
    f.t(166, 280, "法无我 · 离妄想", 10, LG)
    # 右：三枚等齐异名牌
    cards = [("说如来藏", "开引计我外道"), ("或说无我", "离不实我见"), ("入三解脱门", "无相无愿空")]
    cy = 178
    for i, (a, b) in enumerate(cards):
        y = cy + i * 66
        f.rect(380, y, 262, 52, BR, P, 1.0)
        f.t(511, y + 22, a, 13, INK)
        f.t(511, y + 40, b, 10, LG)
        f.arr(214, 262, 378, y + 26, BR, 1.0)
    f.t(380, 392, "同泥异器，器不离泥；异名显义，非藏外别有我", 11, BR)
    f.concl("藏是无我离妄想之方便假名，非同外道常住实我")
    return f.save(str(OUT))


def fig_zongshuo():
    f = Fig("宗通与说通", "lc7-zongshuo")
    # 左右两格
    f.rect(80, 150, 280, 200, BR, P, 1.2)
    f.rect(400, 150, 280, 200, BR, P, 1.2)
    f.t(220, 186, "宗 通", 15, OCH)
    f.t(540, 186, "说 通", 15, OCH)
    f.t(220, 232, "缘自得胜进", 12, INK)
    f.t(220, 262, "离言说文字妄想", 11, BR)
    f.t(220, 290, "自觉地自相 · 降伏魔外", 11, BR)
    f.t(540, 232, "说九部种种教法", 12, INK)
    f.t(540, 262, "离异不异有无相", 11, BR)
    f.t(540, 290, "方便随顺 · 令得度脱", 11, BR)
    # 中缝一心相连
    f.dot(380, 250, 5, OCH)
    f.line(360, 250, 375, 250, BR, 1.0)
    f.line(385, 250, 400, 250, BR, 1.0)
    f.t(380, 392, "内证而后他说；说不离宗，宗不废说", 11, BR)
    f.concl("宗是内证自觉，说是方便度他；宗说不相离")
    return f.save(str(OUT))


def fig_erwowo():
    f = Fig("二无我 · 人法双破", "lc5-erwowo")
    # 外框：人我执；内框：法我执；中心无我
    f.rect(210, 148, 340, 204, BR, P, 1.2)
    f.t(236, 172, "人我执（补特伽罗）", 10, LG, 'start')
    f.rect(270, 192, 220, 116, BR, P, 1.0)
    f.t(290, 214, "法我执（诸法自体）", 10, LG, 'start')
    f.dot(380, 250, 5, OCH)
    f.t(380, 278, "无我", 13, OCH)
    f.t(380, 384, "外破人我、内破法我；二障（烦恼·所知）、二死（分段·变易）俱离", 11, BR)
    f.concl("觉人法无我、断障离死，是名佛知觉")
    return f.save(str(OUT))


def fig_liju():
    f = Fig("离一异 · 离四句", "lc6-liju")
    # 左列四句边见牌
    sides = ["一异", "俱不俱", "有无非有非无", "常无常"]
    for i, s in enumerate(sides):
        y = 150 + i * 56
        f.rect(110, y, 190, 42, BR, P, 1.0)
        f.t(205, y + 26, s, 12, INK)
    # 中缝断口：四句不通圣智
    f.line(360, 140, 360, 330, LINE, 1.2, "4,4")
    f.t(470, 214, "自觉圣智", 14, OCH, 'start')
    f.t(470, 244, "离四句 · 觉自心现量", 11, BR, 'start')
    f.t(470, 272, "外性非性，不坏缘起", 10, LG, 'start')
    f.t(380, 384, "离二边不是折中骑墙；四句皆是妄想计著，圣智俱离", 11, BR)
    f.concl("离一异俱不俱有无常无常，入第一真实义")
    return f.save(str(OUT))


def fig_yishen():
    f = Fig("三种意生身", "lc9-yishen")
    # 三级递升台阶（左低右高），表三品依地分齐
    f.rect(110, 300, 170, 56, BR, P, 1.0)
    f.rect(290, 250, 170, 106, BR, P, 1.0)
    f.rect(470, 200, 170, 156, BR, P, 1.0)
    f.t(195, 324, "三昧乐正受", 11, INK)
    f.t(195, 342, "三·四·五地", 9, LG)
    f.t(375, 284, "觉法自性性", 11, INK)
    f.t(375, 302, "第八地 · 如幻三昧", 9, LG)
    f.t(555, 234, "种类俱生无行作", 11, INK)
    f.t(555, 252, "觉一切佛法 · 自得乐相", 9, LG)
    f.t(380, 384, "无生法忍所得，如幻梦水月镜像；非外道五通，非实有色身", 11, BR)
    f.concl("三品依地分齐，如幻三昧一时俱生，成熟众生")
    return f.save(str(OUT))


def fig_zijue():
    f = Fig("自觉圣智境界", "lc8-zijue")
    # 中心自觉圣智圆，外五法自性点环绕内收
    f.ring(380, 250, 46, OCH, 1.4)
    f.t(380, 255, "自觉圣智", 12, OCH)
    pts = [(380, 130), (494, 213), (450, 347), (310, 347), (266, 213)]
    for x, y in pts:
        f.dot(x, y, 4, BR)
        f.arr(x, y, 380 + (x - 380) * 0.55, 250 + (y - 250) * 0.55, BR, 0.9)
    f.t(380, 112, "五法自性 · 不实妄想（外绕）", 10, LG)
    f.t(380, 384, "摄所摄计著、堕有无见皆向外驰；觉自心现量，妄想不生", 11, BR)
    f.concl("身心转变，离五法自性事见，入如来自觉境界")
    return f.save(str(OUT))


def fig_niepan():
    f = Fig("涅槃与不生不灭", "lc10-niepan")
    # 左竖轴，四级递进横带自左向右收归涅槃
    f.line(150, 140, 150, 330, BR, 1.0)
    steps = [("无生", 150, 120), ("无灭", 200, 180), ("寂灭", 250, 240), ("自性涅槃", 300, 300)]
    for lab, y, w in steps:
        f.rect(150, y - 18, w, 36, BR, P, 1.0)
        f.t(166, y + 4, lab, 12, INK, 'start')
    f.t(380, 384, "无事无因、无攀缘，出过一切虚伪；离根量言说，非离法外别证一境", 11, BR)
    f.concl("无生则无灭，寂灭即自性涅槃；真实义见，离妄想心心数法")
    return f.save(str(OUT))


def fig_fahui():
    f = Fig("法会请起 · 大慧上首", "lc1-fahui")
    # 上：佛座高台（不绘佛像）
    f.rect(250, 116, 260, 40, BR, P, 1.2)
    f.t(380, 141, "佛住楞伽山顶", 12, INK)
    # 左：赞偈四短横，表离四见
    verses = ["离生灭", "离心识", "离断常", "离我法"]
    for i, v in enumerate(verses):
        y = 176 + i * 32
        f.rect(110, y - 12, 150, 24, BR, P, 1.0)
        f.t(185, y + 4, v, 11, INK)
    f.t(185, 316, "偈赞离执 · 智不得有无而兴大悲", 10, LG)
    # 右：大慧上首突出牌（赭边）
    f.rect(430, 196, 200, 70, OCH, P, 1.4)
    f.t(530, 226, "大慧上首", 13, OCH)
    f.t(530, 250, "合掌请问 · 百八义仰咨", 10, BR)
    # 台下众列：堪闻之机
    for i in range(7):
        f.dot(250 + i * 43, 340, 4, BR)
    f.t(380, 372, "大比丘僧 · 大菩萨众，于五法自性识、二无我究竟通达，堪闻此藏识之谈", 10, LG)
    f.concl("大慧为上首请问，佛许为说自证自觉之境界")
    return f.save(str(OUT))


def fig_baiwen():
    f = Fig("百八问 · 百八句", "lc2-baiwen")
    # 左右双牌：立句 / 遣句
    f.rect(110, 150, 150, 44, BR, P, 1.2)
    f.t(185, 178, "立句", 13, INK)
    f.rect(500, 150, 150, 44, BR, P, 1.2)
    f.t(575, 178, "遣句", 13, INK)
    # 中缝虚线（句非住句）
    f.line(380, 140, 380, 320, LINE, 1.2, "4,4")
    # 六行三列对句点阵：左立右遣，浅线相连中缝开断口
    for r in range(6):
        y = 216 + r * 18
        for c in range(3):
            lx = 150 + c * 30
            rx = 550 + c * 30
            f.dot(lx, y, 3, BR)
            f.dot(rx, y, 3, BR)
            f.line(lx + 4, y, rx - 4, y, LINE, 0.8)
            f.gap(372, y, 388, y, half=7)
    f.t(380, 344, "百八组对句 · 先佛所传，应当修学", 10, LG)
    f.concl("句句先立即遣，两边俱离；句非住句，法执无处落脚")
    return f.save(str(OUT))


def fig_liutong():
    f = Fig("结经流通 · 偈颂付嘱", "lc12-liutong")
    # 上：偈颂牌，四经同制断肉
    f.rect(170, 116, 420, 64, BR, P, 1.2)
    f.t(380, 142, "缚象经 · 大云经 · 央掘利魔罗经 · 楞伽经", 12, INK)
    f.t(380, 164, "同制断肉 · 无量因缘不应食肉", 10, BR)
    # 慈心横带
    f.rect(170, 206, 420, 32, BR, P, 1.0)
    f.t(380, 227, "长养慈心 · 不令众生惊怖，障圣道故遮五种十种", 11, INK)
    # 下：受持行列，付嘱传持
    for i in range(6):
        f.rect(150 + i * 72, 286, 60, 40, BR, P, 1.0)
        f.t(180 + i * 72, 310, ["受", "持", "读", "诵", "成", "熟"][i], 11, INK)
    f.t(380, 352, "佛以法付菩萨，令后世受持、成熟众生", 10, LG)
    f.concl("以慈戒结一经，解行相应；付嘱传持，流布后世")
    return f.save(str(OUT))


def fig_changwu():
    f = Fig("破外道常无常计", "lc11-changwu")
    # 中央如来离二边；左右常、无常二边加叉
    f.rect(280, 188, 200, 72, BR, P, 1.2)
    f.t(380, 218, "如来", 11, LG)
    f.t(380, 240, "非常非无常", 13, OCH)
    f.rect(90, 198, 120, 52, BR, P, 1.0)
    f.t(150, 228, "常", 13, INK)
    f.xmark(238, 224, 7)
    f.rect(550, 198, 120, 52, BR, P, 1.0)
    f.t(610, 228, "无常", 13, INK)
    f.xmark(522, 224, 7)
    # 下七小点：七种无常皆自心妄想
    for i in range(7):
        f.dot(250 + i * 44, 326, 3, BR)
    f.t(380, 352, "七种无常 · 皆是自心妄想，非常无常性", 10, LG)
    f.t(380, 384, "常堕作者有作过，无常堕所作断灭过；离一异俱不俱，故不可说", 11, BR)
    f.concl("言说分别生则有过；分别觉灭，寂静慧永离常无常熏")
    return f.save(str(OUT))


if __name__ == "__main__":
    for fn in (fig_fahui, fig_baiwen,
               fig_haishang, fig_niju, fig_zongshuo,
               fig_erwowo, fig_liju, fig_yishen,
               fig_zijue, fig_niepan, fig_changwu,
               fig_liutong):
        print(fn())
