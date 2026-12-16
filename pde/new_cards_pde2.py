# -*- utf-8 -*-
"""偏微分牌组补卡(第 0/4/5 章缺口). 默认 dry-run, 有 NEW-PDE 标记文件才落库."""
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from anki.notes import Note

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "NEW-PDE"))

CARDS = [
# (标签, 正面, 背面)
("pde::0",
 "七个典型线性方程各是什么? 它们分别落在二阶三类的哪一类? 板振动与线弹性为什么不是同一件东西?",
 "扩散 $u_t-\\Delta{}u=f$: 抛物, 时间一阶; Poisson $-\\Delta{}u=f$: 椭圆, 定常扩散的极限; Helmholtz $-\\Delta{}u=\\lambda{}u$: 椭圆, $\\lambda$ 是待定的谱参数而不是源, 属特征值问题; 线性输运 $u_t+\\sum{}b_iu_{x_i}=0$: 一阶, 只有特征没有类型; 波动 $u_{tt}-a^2\\Delta{}u=0$: 双曲, 时间二阶故两个初值.<br><br>板振动 $u_{tt}-\\Delta^2u=0$ 空间是四阶算子, 每条边要给两个边界条件 (位移与弯矩, 或位移与剪力), 不是波动方程的改写; 线弹性 $\\mathbf{u}_{tt}-\\mu\\Delta\\mathbf{u}-(\\lambda+\\mu)\\nabla(\\nabla\\cdot\\mathbf{u})=0$ 是方程组, $\\nabla(\\nabla\\cdot\\mathbf{u})$ 那一项把纵波与横波分成两支不同速度, 单看一个分量不封闭."),

("pde::0",
 "Black-Scholes 与 Fokker-Planck 是同一类方程吗? 前向与后向的区别落在哪个位置?",
 "Black-Scholes $\\frac12\\sigma^2S^2V_{SS}+rSV_S+V_t-rV=0$ 在 $S,T$ 上是抛物型, 但它配的是终值条件 $V(S,T)$ (到期支付), 从 $T$ 往回解, 时间方向与热方程相反.<br><br>Fokker-Planck (Kolmogorov 前向) $u_t-\\sum\\frac{\\partial^2(a_{ij}u)}{\\partial{}x_i\\partial{}x_j}-\\sum\\frac{\\partial(b_iu)}{\\partial{}x_i}=0$ 演化的是概率密度, 配初始分布, 往后算; Kolmogorov 后向 $u_t-\\sum{}a_{ij}u_{x_ix_j}-\\sum{}b_iu_{x_i}=0$ 算的是 $u(x,t)=E[f(X_T)]$, 从终值往回算.<br><br>两者的微分算子只差作用对象: 前向把算子作用在 $a_{ij}u$, $b_iu$ 上, 后向作用在 $u$ 上, 两算子互为 $L^2$ 伴随. 故一对方程配一对方向, 前向配初值, 后向配终值."),

("pde::0",
 "十个非线性方程的非线性各从哪一项来? 哪些属守恒律型, 哪些属几何型?",
 "守恒律与输运一类: 反应-扩散 $u_t-\\Delta{}u=f(u)$ 的非线性在源; 多孔介质 $u_t-\\Delta(u^\\gamma)=0$ 的扩散系数随 $u$ 变, 属退化抛物; Burgers $u_t+\\left(\\frac12u^2\\right)_x=0$ 的通量非线性, 特征一相交就出激波; 单个守恒律 $u_t+\\operatorname{div}\\mathbf{F}(u)=0$ 是它的散度形式; KdV $u_t+uu_x+u_{xxx}=0$ 的非线性与色散平衡, 平衡点是孤立子; Navier-Stokes 的非线性在对流项 $\\mathbf{u}\\cdot\\nabla\\mathbf{u}$.<br><br>几何与一阶完全非线性一类: Eikonal $|\\nabla{}u|=c(\\mathbf{x})$ 来自几何光学; 极小曲面 $\\operatorname{div}\\left(\\frac{Du}{(1+|Du|^2)^{1/2}}\\right)=0$; Monge-Ampère $\\det(D^2u)=f$; Hamilton-Jacobi $u_t+H(\\nabla{}u,\\mathbf{x})=0$. 前三者非线性只在梯度, 最后一个在梯度与状态都非."),

("pde::0",
 "偏微分方程的任务为什么不是求解? 古典解与广义解的分工是什么?",
 "大多数方程没有显式解, 能做的是研究方程与解的性质: 存在性, 唯一性, 稳定性, 正则性, 渐近行为与奇性结构. 解本身常常只能写成级数, 积分或隐式形式, 性质才是可证的对象.<br><br>古典解要求 $u$ 连同方程里出现的各阶导数都连续, 这条会把自然的数据挡在外面: 间断初值, 集中力, 带角点的边界. 广义解把\"逐点解方程\"换成\"对一族试验函数成立\", 让这类数据有解, 代价是正则性要另立定理, 且弱解可能不唯一, 需要熵条件或粘性解一类附加准则.<br><br>讲义幻灯片另记两则进展: 2026 年 Fields 奖得主邓煜证明牛顿多体长时间动力学收敛到 Boltzmann 方程; 2026 年 9 月 OpenAI 给出三维 Navier-Stokes 奇异性存在性的构造 (能量有限而速度发散), 尚未经数学家验证."),

("pde::4",
 "第三边值 $\\partial_\\nu{}u+\\sigma{}u=0$ 时, 能量为什么多出一项边界势能? $\\sigma$ 为什么必须为正?",
 "乘 $2u_t$ 积分分部之后, 边界项 $-a^2\\int_{\\partial\\Omega}u_t\\partial_\\nu{}udS$ 不再消失, 用边条件把 $\\partial_\\nu{}u$ 换成 $-\\sigma{}u$, 得 $+a^2\\sigma\\int_{\\partial\\Omega}u_tudS$, 恰是 $\\frac{a^2\\sigma}2\\int_{\\partial\\Omega}u^2dS$ 的时间导数. 故取 $E=\\frac12\\int_\\Omega(u_t^2+a^2|\\nabla{}u|^2)+\\frac{a^2\\sigma}2\\int_{\\partial\\Omega}u^2dS$, 有 $E'\\equiv0$, 且 $E(t)=E(0)=\\frac12\\int_\\Omega(\\psi^2+a^2|\\nabla\\phi|^2)+\\frac{a^2\\sigma}2\\int_{\\partial\\Omega}\\phi^2dS$.<br><br>这一项是边界上储存的势能: 第三类边界允许能量停在边界, 右侧 $-\\sigma{}u$ 相当于边界弹簧. 它要能充当控制量须非负, 即 $\\sigma>0$; $\\sigma\\le0$ 时 $E$ 只是守恒而不再控制解, 先验估计这一步就断."),

("pde::4",
 "一端固定、一端阻尼 $u_x(1,t)+cu_t(1,t)=0$ 的一维问题, 能量为什么只减不增? 这一步给出了什么, 缺了什么?",
 "取 $E=\\frac12\\int_0^1(u_t^2+u_x^2)dx$, 求导得 $E'=\\int_0^1(u_tu_{tt}+u_xu_{xt})dx$, 把 $u_{tt}$ 换成 $u_{xx}$, 并把 $u_xu_{xt}$ 写成 $\\frac{\\partial}{\\partial{}x}(u_xu_t)-u_{xx}u_t$, 被积的两项 $u_tu_{xx}$ 相消, 只剩 $(u_xu_t)|_0^1$. $x=0$ 处 $u_t=0$, $x=1$ 处 $u_x=-cu_t$, 故 $E'=-cu_t^2(1,t)\\le0$.<br><br>给出的只有单调性, 以及减小的机制: 端点速度的平方乘以阻尼系数 $c$, 内部不耗散, 能量只从端点漏走. 缺的是速率: 由 $E'\\le0$ 到 $E(t)\\le{}Ce^{-kt}E(0)$ 这一步靠这条式子推不出来, 须另找乘子."),

("pde::4",
 "乘子 $xu_x$ 怎么把单调性升级成指数衰减? $\\beta<\\frac{2c}{1+c^2}$ 这条限制从哪来?",
 "用 $xu_x$ 乘方程积分, 令 $e(t)=\\int_0^1xu_xu_tdx$, 分部积分并用两个边条件得 $e'(t)=\\frac{1+c^2}2u_t^2(1,t)-E(t)$; 又 $|e|\\le\\int_0^1|u_t||u_x|\\le{}E$, 故 $e$ 与 $E$ 同阶.<br><br>取 $\\overline{E}=E+\\beta{}e$, $\\beta\\in(0,1)$, 则 $(1-\\beta)E\\le\\overline{E}\\le(1+\\beta)E$, 且 $\\overline{E}'=-cu_t^2(1,t)+\\frac{\\beta(1+c^2)}2u_t^2(1,t)-\\beta{}E$. 端点速度这一项的系数是 $c-\\frac{\\beta(1+c^2)}2$, 要它为正才把整块消掉, 即 $\\beta<\\frac{2c}{1+c^2}$; 消掉后剩 $-\\beta{}E\\le-\\frac{\\beta}{1+\\beta}\\overline{E}$, Gronwall 给 $\\overline{E}(t)\\le\\overline{E}(0)e^{-\\frac{\\beta}{1+\\beta}t}$, 夹回得 $E(t)\\le\\frac{1+\\beta}{1-\\beta}e^{-\\frac{\\beta}{1+\\beta}t}E(0)$.<br><br>衰减率与前置因子都是乘子的代价: $\\beta$ 取小则前置因子接近 $1$, 但指数率也变小, 常数不是最优."),

("pde::4",
 "初值问题的能量估计为什么要把积分域选成光锥? 锥面项怎么消掉? 唯一性与稳定性为什么只能逐锥陈述?",
 "在 $\\mathbb{R}^n$ 上固定区域 $\\Omega$ 没有整体界: 边界在无穷远, 分部积分的边界项消不掉. 取 $\\Omega_R^t=\\{x:|x|\\le{}R-at\\}$, $0\\le{}t\\le{}R/a$, 对它求导时上限 $R-at$ 收缩, 带出锥面项 $-a\\int_{|x|=R-at}(u_t^2+a^2|\\nabla{}u|^2)dS$, 与体积分分部后的 $+2a^2\\int_{\\partial\\Omega_R^t}u_t\\partial_\\nu{}udS$ 合并, 正好配成 $-a\\int_{|x|=R-at}(u_t-a\\partial_\\nu{}u)^2dS\\le0$.<br><br>能配成平方, 是因为积分域的收缩速度恰好等于波速 $a$; 换成固定区域或别的收缩率都会剩一个不控的交叉项, 这就是选光锥的理由. 于是 $E'\\le{}E+\\int_{\\Omega_R^t}f^2$, Gronwall 给 $E(t)\\le{}E(0)e^t+\\int_0^tds\\int_{\\Omega_R^s}e^{t-s}f^2$, $E(0)=\\int_{|x|\\le{}R}(\\psi^2+a^2|\\nabla\\phi|^2)$. $E_0$ 同法, 锥面项是 $-a\\int_{|x|=R-at}u^2\\le0$, 直接舍去.<br><br>唯一性与稳定性只能逐锥陈述: 没有不动的区域, 界随 $t$ 缩小; 要整体结论须把 $R$ 取到 $at_{max}$ 之外, 这正是有限传播速度. 证明仍是差解读加两条 Gronwall, 与初边值情形同型."),

("pde::5",
 "第 5 章证的是什么? 为什么外球条件不够用, 而内凹顶点仍然是正则边界点?",
 "结论: $\\Omega\\subset\\mathbb{R}^2$ 有界多边形, $g\\in{}C(\\partial\\Omega)$, 其 Perron 解 $u$ 对每个 $x_0\\in\\partial\\Omega$ 满足 $\\lim_{\\Omega\\ni{}x\\to{}x_0}u(x)=g(x_0)$, 补定义后 $u\\in{}C(\\overline\\Omega)$; 内角 $\\alpha>\\pi$ 的内凹顶点也成立.<br><br>Perron 方法自身只给内部调和与\"边界条件进入上、下解构造\", 到边界连续还差一步, 而且难处只在内凹顶点: 直边与外凸顶点都能放外球. 外球条件只是造障碍函数的一种充分条件, 不是正则性的必要条件, 内凹顶点放不下与区域外切的圆盘, 但保留着明确的扇形几何, 分离变量能在扇形里造出调和、随 $r\\to0$ 归零的正函数."),

("pde::5",
 "内凹顶点附近怎么化成扇形? 首模式 $w_0=r^\\beta\\sin\\beta\\theta$ 为什么不够用?",
 "旋转到原点内角 $\\pi<\\alpha<2\\pi$, 充分小的 $\\rho_0$ 内 $\\Omega\\cap{}B_{\\rho_0}=\\{(r,\\theta):0<r<\\rho_0,\\ 0<\\theta<\\alpha\\}$. 记 $D_\\rho=\\Omega\\cap{}B_\\rho$, $A_\\rho=\\{r=\\rho,0\\le\\theta\\le\\alpha\\}$; $\\partial{}D_\\rho$ 由两条直边的一部分、圆弧 $A_\\rho$ 与顶点组成. 因 $\\alpha>\\pi$, 两直边在 $\\partial\\Omega$ 上, 圆弧落在 $\\Omega$ 内部, 圆弧上没有任何边值数据.<br><br>首模式 $w_0=r^\\beta\\sin(\\beta\\theta)$, $\\beta=\\pi/\\alpha\\in(0,1)$: 在扇形内调和, 两直边上为零, 顶点处 $w_0\\to0$. 但 $\\sin(\\beta\\theta)$ 在 $\\theta=0$ 与 $\\alpha$ 处为零, 故 $A_\\rho$ 两端 $w_0=0$, 整条圆弧上没有与 $\\rho$ 无关的正下界, 比较论证缺一个压住振幅的量, 用不上."),

("pde::5",
 "放大扇形上的 $w=r^\\gamma\\sin\\gamma(\\theta+\\delta)$ 为什么能拿到一致正下界? 代价是什么?",
 "取 $\\delta>0$ 使 $\\alpha+2\\delta<2\\pi$, $\\widetilde\\alpha=\\alpha+2\\delta$, $\\gamma=\\pi/\\widetilde\\alpha$, 在 $\\delta$ 外扩的扇形 $-\\delta<\\theta<\\alpha+\\delta$ 上定义 $w=r^\\gamma\\sin(\\gamma(\\theta+\\delta))$.<br><br>三条性质: 其一, 极坐标下径向项给 $\\gamma^2r^{\\gamma-2}\\sin$, 角向二阶导数给 $-\\gamma^2r^{\\gamma-2}\\sin$, 相加为零, 故 $w$ 在放大扇形内调和; 其二, 扇形内 $\\gamma\\delta\\le\\gamma(\\theta+\\delta)\\le\\pi-\\gamma\\delta$, 故 $\\sin\\ge\\sin(\\gamma\\delta)>0$, 且 $w\\le{}r^\\gamma\\to0$; 其三, 圆弧 $A_\\rho$ 上 $w\\ge{}m_\\rho=\\rho^\\gamma\\sin(\\gamma\\delta)>0$, 与 $\\theta$ 无关.<br><br>代价是放大使 $\\widetilde\\alpha>\\alpha$, 于是 $\\gamma<\\beta$, 顶点附近衰减比首模式更慢; 换来的正是 $A_\\rho$ 端点不为零, 一致正下界在整条圆弧上成立."),

("pde::5",
 "直边内部与外凸顶点怎么处理? 为什么边界连续与顶点处梯度爆破可以同时成立?",
 "直边内部可取足够小的外圆盘与 $\\Omega$ 外切, 用通常的外球障碍函数; 凸顶点 $\\alpha<\\pi$ 时 $\\beta=\\pi/\\alpha>1$, 首模式 $w_0$ 本身就是可用障碍, 连放大扇形都不必. 三段合并得 $u\\in{}C(\\overline\\Omega)$.<br><br>另一方面内凹角 $\\beta<1$ 使 $|\\nabla{}w_0|=\\beta{}r^{\\beta-1}\\to\\infty$: 解在顶点附近梯度确实爆破. 但本章的证明只用到 $\\Delta{}w=0$, $w>0$, $w\\to0$ 与 $A_\\rho$ 上的正下界, 从不要求 $\\nabla{}w$ 有界, 故函数值的边界连续性与导数的奇性互不相干.<br><br>这也说明用外球条件去判正则性会漏掉内凹顶点: 那里缺的是圆盘, 并不缺扇形."),
]


def main():
    col = Collection(COL)
    did = col.decks.id(DECK)
    # 取现有笔记的模型与字段名
    cards = col.find_cards('deck:"%s"' % DECK)
    n0 = col.get_note(col.get_card(cards[0]).nid)
    model = n0.note_type()
    fname = [f["name"] for f in model["flds"]]
    print("模型", model["name"], "字段", fname, "现有卡", len(cards))
    if len(fname) != 2:
        print("字段数不是 2, 停")
        col.close(); sys.stdout.flush(); os._exit(1)
    if not APPLY:
        print("DRY-RUN: 将新增", len(CARDS), "张")
        for i, (tag, front, back) in enumerate(CARDS, 1):
            print("  %2d [%s] %s" % (i, tag, front[:48]))
        col.close(); sys.stdout.flush(); os._exit(0)
    new_ids = []
    for tag, front, back in CARDS:
        n = col.new_note(model)
        n[fname[0]] = front
        n[fname[1]] = back
        n.tags = [tag]
        col.add_note(n, did)
        new_ids.append(n.id)
    print("新增笔记", len(new_ids))
    # 全牌组按 章序 -> 原 due -> nid 重排
    rows = []
    for cid in col.find_cards('deck:"%s"' % DECK):
        c = col.get_card(cid)
        n = col.get_note(c.nid)
        ch = 99
        for t in n.tags:
            if t.startswith("pde::"):
                try:
                    ch = int(t.split("::")[1])
                except ValueError:
                    pass
        rows.append((ch, c.due, c.nid, cid))
    rows.sort()
    order = [r[3] for r in rows]
    col.sched.reposition_new_cards(order, 1, 1, False, False)
    print("重排", len(order), "张")
    cnt = {}
    for cid in col.find_cards('deck:"%s"' % DECK):
        c = col.get_card(cid)
        cnt[(c.type, c.queue)] = cnt.get((c.type, c.queue), 0) + 1
    print("状态分布", cnt)
    print("牌组卡数", len(col.find_cards('deck:"%s"' % DECK)),
          "全库卡", col.db.scalar("select count(*) from cards"))
    col.close()
    sys.stdout.flush()
    os._exit(0)


main()

