# -*- coding: utf-8 -*-
"""重建 第七批: 第 5 章. 默认 dry-run, NEW-PDE7 才落库."""
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "NEW-PDE7"))

CARDS = [
("pde::5",
 "Perron 解的\"满足边值\"为什么起初不算数? 本章定理 5.1.2 说什么? 为什么只需处理内凹顶点?",
 "Perron 解在 $\\Omega$ 内调和, 但 $u=g$ 只表示边界条件进入了上、下解的定义 ($\\limsup s\\le{}g$), 并不自动意味着每个边界点都能连续取到值; 第二章的存在性正停在这一步.<br><br>定理 5.1.2: 有界多边形区域, $g\\in{}C(\\partial\\Omega)$, 则对任意 $x_0\\in\\partial\\Omega$ 有 $\\lim_{\\Omega\\ni{}x\\to{}x_0}u(x)=g(x_0)$, 补充定义后 $u\\in{}C(\\overline\\Omega)$; 内角大于 $\\pi$ 的内凹顶点也不例外.<br><br>只需处理内凹顶点: 直边内部可用外球条件; 凸顶点 $\\alpha<\\pi$ 时 $\\beta=\\pi/\\alpha>1$, 首个分离变量模式本身就是可用障碍函数, 甚至不必放大扇形.<br><br>这一节要记的着眼点: 外球条件只是构造障碍函数的充分条件, 不是边界点正则的必要条件; 内凹顶点放不下外切圆盘, 但扇形几何仍在, 分离变量正好给出该扇形里调和且随 $r\\to0$ 趋于零的正函数."),

("pde::5",
 "内凹顶点附近的局部扇形怎么刻画? $A_\\rho$ 为什么没有边值数据可用? 这一点给比较论证带来什么麻烦?",
 "设原点内角 $\\pi<\\alpha<2\\pi$; 旋转后对充分小 $\\rho_0$ 有 $\\Omega\\cap{}B_{\\rho_0}=\\{(r,\\theta):0<r<\\rho_0, 0<\\theta<\\alpha\\}$. 记 $D_\\rho=\\Omega\\cap{}B_\\rho$, $A_\\rho=\\{r=\\rho, 0\\le\\theta\\le\\alpha\\}$: $\\partial{}D_\\rho$ 由两条直边的一段、圆弧 $A_\\rho$ 与顶点 $0$ 组成.<br><br>$\\alpha>\\pi$ 使 $D_\\rho$ 的两条直边都落在 $\\partial\\Omega$ 上 (边值 $g$ 在那里可用), 而圆弧 $A_\\rho$ 完全落在 $\\Omega$ 内部: 它不是真正边界, 没有数据.<br><br>麻烦: 比较论证需要一个在 $\\partial{}D_\\rho$ 上可控的外围, 但圆弧上的值由解自身决定; 于是只能靠障碍函数在圆弧上给出与 $r$ 无关的正下界, 用它把圆弧上的贡献压掉. 这一条决定了下一张卡为什么必须放大扇形."),

("pde::5",
 "首个分离变量模式是什么? 它在两条直边上为什么为零? 为什么它不能直接用作比较的障碍函数?",
 "$w_0=r^\\beta\\sin(\\beta\\theta)$, $\\beta=\\pi/\\alpha$. 极坐标下角向方程要求 $\\beta^2$ 配 $\\sin\\beta\\theta$, 而 $\\theta=\\alpha$ 处为零需 $\\beta\\alpha=\\pi$, 故 $\\beta=\\pi/\\alpha$; 内凹角 $\\alpha>\\pi$ 给 $\\beta<1$.<br><br>它在 $0<\\theta<\\alpha$ 内调和, 在两条直边 $\\theta=0$ 与 $\\theta=\\alpha$ 上为零; 但当 $\\theta$ 走到端点 $0$ 或 $\\alpha$ 时 $\\sin(\\beta\\theta)=0$, 故在圆弧 $A_\\rho$ 的两个端点 $w_0=0$.<br><br>于是 $w_0$ 在整条闭圆弧上没有一致正下界, 下确界是 0; 而比较论证要用一个与 $r$ 无关的正量压住振幅 $M$, 一旦 $m=0$ 就压不住.<br><br>另一面: $\\beta<1$ 使 $|\\nabla{}w_0|=\\beta{}r^{\\beta-1}\\to\\infty$, 这也是不能直接拿它估导数的原因."),

("pde::5",
 "放大扇形上的障碍函数怎么定义? 为什么取 $\\gamma=\\pi/(\\alpha+2\\delta)$? 三条性质各怎么证? $m_\\rho$ 是什么?",
 "取 $\\delta>0$ 使 $\\alpha+2\\delta<2\\pi$, 令 $\\widetilde\\alpha=\\alpha+2\\delta$, $\\gamma=\\pi/\\widetilde\\alpha$, 在放大扇形 $-\\delta<\\theta<\\alpha+\\delta$ 中定义 $w=r^\\gamma\\sin(\\gamma(\\theta+\\delta))$.<br><br>意图: 把区域外两侧各一窄条也算进来, 使 $\\theta=0,\\alpha$ 不再是零点, $w$ 在 $A_\\rho$ 两端都正, 从而整条圆弧上有一致正下界; 代价是 $\\gamma<\\beta$, 衰减比首模式慢.<br><br>三条性质: 一, $w$ 在放大扇形内调和. 代入 $\\Delta{}w=w_{rr}+\\frac1rw_r+\\frac{1}{r^2}w_{\\theta\\theta}$, 径向贡献 $\\gamma^2r^{\\gamma-2}\\sin$, 角向贡献 $-\\gamma^2r^{\\gamma-2}\\sin$, 相消为零.<br><br>二, $w>0$ 于 $D_\\rho\\setminus\\{0\\}$: 当 $0\\le\\theta\\le\\alpha$ 时 $\\gamma\\delta\\le\\gamma(\\theta+\\delta)\\le\\pi-\\gamma\\delta<\\pi$, 故 $\\sin(\\gamma(\\theta+\\delta))\\ge\\sin(\\gamma\\delta)>0$; 又 $0<w\\le{}r^\\gamma$, 故 $w\\to0$.<br><br>三, 圆弧下界 $w\\ge{}m_\\rho:=\\rho^\\gamma\\sin(\\gamma\\delta)>0$: 在 $A_\\rho$ 上 $r=\\rho$, 再用同一不等式.<br><br>$\\gamma\\delta>0$ 与 $\\gamma(\\alpha+\\delta)=\\pi-\\gamma\\delta$ 这两处把端点都留在了 $\\sin$ 的单调段内, 正是\"放大\"换来的余量."),

("pde::5",
 "内凹顶点连续性怎么用 Perron 比较证? 上界 $s-C_\\rho{}w-\\epsilon$ 在直边与圆弧上各怎么处置? 为什么这一步不必先假设极限存在?",
 "不妨 $g(0)=0$, $M=\\sup|g|>0$. 给 $\\epsilon$ 后, 由 $g$ 在原点连续取 $\\rho<\\rho_0$ 使 $|g|<\\epsilon$ 于 $\\partial\\Omega\\cap{}B_\\rho$; 再取 $C_\\rho\\ge{}M/m_\\rho=M/(\\rho^\\gamma\\sin(\\gamma\\delta))$, 目标是不等式 $|u|\\le\\epsilon+C_\\rho{}w$ 于 $D_\\rho$.<br><br>上界: 对 Perron 下函数 $s$ (下调和且 $\\limsup s\\le{}g$), 考虑 $s-C_\\rho{}w-\\epsilon$. 直边部分 (含顶点 $0$): $\\limsup\\le{}g-\\epsilon\\le0$. 圆弧 $A_\\rho$ 上: $s\\le{}M$ 且 $w\\ge{}m_\\rho$, 故 $s-C_\\rho{}w-\\epsilon\\le{}M-C_\\rho{}m_\\rho-\\epsilon\\le0$. 于是对 $D_\\rho$ 用下调和函数最大值原理得 $s\\le\\epsilon+C_\\rho{}w$, 对所有下函数取上确界即 $u\\le\\epsilon+C_\\rho{}w$.<br><br>下界: 对 $-g$ 重复 (或直接用 Perron 上函数), 得 $u\\ge-\\epsilon-C_\\rho{}w$; 合并 $|u|\\le\\epsilon+C_\\rho{}w$.<br><br>最后令 $x\\to0$: $\\limsup|u|\\le\\epsilon+C_\\rho\\lim{}w=\\epsilon$, 任意 $\\epsilon$ 故极限为零, 即 $g(0)$.<br><br>关键的一句: 顶点的边界条件是直接施加在每一个下函数 $s$ 上的, 不是施加在尚待研究的极限 $\\lim_{x\\to0}u(x)$ 上, 所以证明没有循环."),

("pde::5",
 "常数 $C_\\rho$ 的依赖次序为什么不能颠倒? 若要求与 $\\epsilon$ 无关会坏在哪? 其余边界点为什么不需要这套构造?",
 "次序是: 先给 $\\epsilon$, 再选 $\\rho$ (由 $g$ 的连续性), 随后定 $C_\\rho$, 最后令 $x\\to0$. 故 $C_\\rho$ 可以依赖 $\\rho$ 与 $\\epsilon$, 这已够用.<br><br>颠倒的坏处: 若先固定 $\\rho$ 再要求 $C_\\rho$ 与 $\\epsilon$ 无关, 就要一个一致估计; 而 $m_\\rho=\\rho^\\gamma\\sin(\\gamma\\delta)$ 随 $\\rho\\to0$ 按 $\\rho^\\gamma$ 急剧退化, $C_\\rho$ 会爆炸, 论证走不下去. 本章不需要这种更强的一致性.<br><br>其余边界点: 边内部有外切小圆盘, 用通常的外球障碍函数 ($b=\\Gamma(re)-\\Gamma(x-y)$ 那类); 凸顶点 $\\alpha<\\pi$ 给 $\\beta>1$, 首个模式本身就是可用障碍, 连放大扇形都不需要.<br><br>合起来: 直边靠外球, 凸顶点靠首模式, 内凹顶点靠放大扇形的 $w$, 三段覆盖整个 $\\partial\\Omega$, 得 $u\\in{}C(\\overline\\Omega)$."),

("pde::5",
 "为什么边界连续与梯度奇性可以并存? 内凹顶点处 $|\\nabla{}w_0|$ 怎么变? 用外球条件判正则性为什么会漏掉内凹顶点?",
 "本章只用了 $\\Delta{}w=0$, $w>0$, $w\\to0$ 与圆弧上的一致正下界, 完全没有要求 $\\nabla{}w$ 有界: 连续性只关心函数值, 不关心导数.<br><br>内凹角 $\\beta=\\pi/\\alpha<1$, 故 $|\\nabla{}w_0|=\\beta{}r^{\\beta-1}\\to\\infty$ ($r\\to0$): 首模式在顶点梯度发散; 二阶导数按 $r^{\\beta-2}$ 更甚. 这是几何决定的下界, 不可能靠光滑化去掉 (与 ch02 的扇形例子同源).<br><br>所以两件事互不相干: 边界连续是函数值的边界正则性, 梯度发散是导数的正则性; 障碍函数只需把解在顶点附近压到任意小的 $\\epsilon$ 内, 它自身在顶点光不光滑不影响论证.<br><br>外球条件漏掉内凹顶点的原因: 那里缺的是圆盘, 并不缺扇形. 判据给的是充分条件, 真正的正则性由障碍函数存在与否决定, 而扇形正好提供了障碍函数."),
]


def main():
    col = Collection(COL)
    did = col.decks.id(DECK)
    cards = col.find_cards('deck:"%s"' % DECK)
    n0 = col.get_note(col.get_card(cards[0]).nid)
    model = n0.note_type()
    names = [f["name"] for f in model["flds"]]
    maxdue = max(col.get_card(c).due for c in cards) if cards else 0
    print("模型", model["name"], "现有卡", len(cards), "末位 due", maxdue)
    if not APPLY:
        print("DRY-RUN:", len(CARDS), "张, 将排在", maxdue + 1, "起")
        for i, (tag, f, b) in enumerate(CARDS, 1):
            print("  %2d [%s] %s" % (i, tag, f[:36]))
        col.close(); sys.stdout.flush(); os._exit(0)
    ids = []
    for tag, f, b in CARDS:
        n = col.new_note(model)
        n[names[0]] = f
        n[names[1]] = b
        n.tags = [tag]
        col.add_note(n, did)
        ids.append(n.id)
    cids = [col.db.scalar("select id from cards where nid=?", nid) for nid in ids]
    cids = [c for c in cids if c]
    col.sched.reposition_new_cards(cids, maxdue + 1, 1, False, False)
    print("新增", len(cids), "排期自", maxdue + 1)
    print("牌组卡数", len(col.find_cards('deck:"%s"' % DECK)),
          "全库卡", col.db.scalar("select count(*) from cards"))
    col.close(); sys.stdout.flush(); os._exit(0)


main()
