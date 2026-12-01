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


if __name__ == "__main__":
    for fn in (fig_haishang, fig_niju, fig_zongshuo,
               fig_erwowo, fig_liju, fig_yishen):
        print(fn())
