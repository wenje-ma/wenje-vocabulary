# -*- coding: utf-8 -*-
"""偏微分牌组重建(第 0/1 章第一批). 默认 dry-run, NEW-PDE 标记才落库."""
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "NEW-PDE"))

# 顺序即 due 顺序: 章序, 章内按讲义条目编号
CARDS = [
# ---------------- 第 0 章 ----------------
("pde::0",
 "七个典型线性方程各是什么? 各自落在二阶三类的哪一类? 板振动与线弹性为什么不是同一件东西?",
 "扩散 $u_t-\\Delta{}u=f$: 抛物, 时间一阶; Poisson $-\\Delta{}u=f$: 椭圆, 定常扩散的极限; Helmholtz $-\\Delta{}u=\\lambda{}u$: 椭圆, $\\lambda$ 是待定谱参数而非源, 属特征值问题; 线性输运 $u_t+\\sum{}b_iu_{x_i}=0$: 一阶, 只有特征没有类型; 波动 $u_{tt}-a^2\\Delta{}u=0$: 双曲, 时间二阶故需两个初值.<br><br>板振动 $u_{tt}-\\Delta^2u=0$ 的空间算子是四阶, 每条边要给两个边界条件 (位移与弯矩, 或位移与剪力), 不是波动方程的改写. 线弹性 $\\mathbf{u}_{tt}-\\mu\\Delta\\mathbf{u}-(\\lambda+\\mu)\\nabla(\\nabla\\cdot\\mathbf{u})=0$ 是方程组, $\\nabla(\\nabla\\cdot\\mathbf{u})$ 把纵波与横波分成两支不同速度, 单取一个分量方程不封闭."),

("pde::0",
 "Black-Scholes, Fokker-Planck 与 Kolmogorov 后向方程各配什么数据? 前向与后向的差别落在算子作用对象上还是时间方向上?",
 "Black-Scholes $\\frac12\\sigma^2S^2V_{SS}+rSV_S+V_t-rV=0$ 是抛物型, 但配终值条件 $V(S,T)$ (到期支付), 从 $T$ 往回解, 时间方向与热方程相反.<br><br>Fokker-Planck (Kolmogorov 前向) $u_t-\\sum\\frac{\\partial^2(a_{ij}u)}{\\partial{}x_i\\partial{}x_j}-\\sum\\frac{\\partial(b_iu)}{\\partial{}x_i}=0$ 演化概率密度, 配初始分布往后算; Kolmogorov 后向 $u_t-\\sum{}a_{ij}u_{x_ix_j}-\\sum{}b_iu_{x_i}=0$ 算 $u(x,t)=E[f(X_T)]$, 从终值往回算.<br><br>两式的差别在算子作用对象: 前向把一阶二阶都作用在 $a_{ij}u$ 与 $b_iu$ 上, 后向作用在 $u$ 上, 两算子互为伴随, 故一对方程配一对方向, 前向配初值, 后向配终值."),

("pde::0",
 "十个非线性方程的非线性各从哪一项来? 哪些属守恒律或输运型, 哪些属几何型?",
 "守恒律与输运型: 反应-扩散 $u_t-\\Delta{}u=f(u)$ 的非线性在源; 多孔介质 $u_t-\\Delta(u^\\gamma)=0$ 的扩散系数随 $u$ 变, 属退化抛物; Burgers $u_t+\\left(\\frac12u^2\\right)_x=0$ 的通量非线性, 特征一相交就出激波; 守恒律 $u_t+\\operatorname{div}\\mathbf{F}(u)=0$ 是它的散度形式; KdV $u_t+uu_x+u_{xxx}=0$ 的非线性与色散平衡出孤立子; Navier-Stokes 的非线性在对流项 $\\mathbf{u}\\cdot\\nabla\\mathbf{u}$.<br><br>几何型: Eikonal $|\\nabla{}u|=c(\\mathbf{x})$ 来自几何光学; 极小曲面 $\\operatorname{div}\\left(\\frac{Du}{(1+|Du|^2)^{1/2}}\\right)=0$; Monge-Ampere $\\det(D^2u)=f$; Hamilton-Jacobi $u_t+H(\\nabla{}u,\\mathbf{x})=0$. 前两条非线性只在梯度, 第三条在梯度与状态都非, 故属一阶或二阶完全非线性."),

("pde::0",
 "偏微分方程的任务为什么不是求解? 古典解与广义解的分工是什么? 讲义记了哪两则进展?",
 "大多数方程没有显式解, 能做的只是研究方程与解的性质: 存在性, 唯一性, 稳定性, 正则性, 渐近行为与奇性结构. 解常只能写成级数, 积分或隐式形式, 性质才是可证的对象.<br><br>古典解要求 $u$ 连同方程里出现的各阶导数都连续, 这条把自然数据挡在外面: 间断初值, 集中力, 带角点的边界. 广义解把逐点解方程换成对一族试验函数成立, 让这类数据有解, 代价是正则性要另立定理, 弱解还可能不唯一, 需熵条件或粘性解一类附加准则.<br><br>讲义幻灯片所记两则: 2026 年 Fields 奖得主邓煜证明牛顿多体长时间动力学收敛到 Boltzmann 方程; 2026 年 9 月 OpenAI 给出三维 Navier-Stokes 奇异性存在性的构造 (能量有限而速度发散), 尚未经数学家验证."),

# ---------------- 第 1 章 1.1 ----------------
("pde::1",
 "热传导方程怎么从能量守恒导出? Fourier 定律与 Gauss 定理各用在哪一步? 为什么最后可以从积分式落到逐点等式?",
 "取子区域 $V$ 与时间段 $[t_1,t_2]$, 三部分写成 $\\int_V(c\\rho{}u|_{t_2}-c\\rho{}u|_{t_1})=\\int_{t_1}^{t_2}\\left(-\\int_{\\partial{}V}\\mathbf{q}\\cdot\\boldsymbol{\\nu}dS+\\int_V\\rho{}F\\right)dt$; 若 $c\\rho{}u$ 对 $t$ 的导数可积, 左端化为 $\\int_{t_1}^{t_2}\\int_V\\partial_t(c\\rho{}u)$.<br><br>$u$ 与 $\\mathbf{q}$ 同时未知, 方程不封闭, 须补本构关系: Fourier 定律 $\\mathbf{q}=-k(x)\\nabla{}u$, $k>0$. 代入后对 $\\int_{\\partial{}V}k\\nabla{}u\\cdot\\boldsymbol{\\nu}dS$ 用 Gauss 散度定理, 得 $\\int_{t_1}^{t_2}\\int_V\\left\\{\\partial_t(c\\rho{}u)-\\nabla\\cdot(k\\nabla{}u)-\\rho{}F\\right\\}=0$.<br><br>逐点这一步靠两条: 被积函数在区域内连续, 且 $V$ 与 $[t_1,t_2]$ 任意. 连续性使变号处有邻域, 任意性把邻域取到任意小, 于是被积函数恒零, 得 $\\partial_t(c\\rho{}u)-\\nabla\\cdot(k\\nabla{}u)=\\rho{}F$.<br><br>取 $c,\\rho,k$ 为常数 (均匀各向同性介质, 非极端温度与压力), 记 $a^2=k/(c\\rho)$, $f=F/c$, 得 $u_t-a^2\\Delta{}u=f$; $f>0$ 是热源, $f<0$ 是热汇. 扩散的浓度方程同形, 只把 $a^2$ 换成扩散系数."),

("pde::1",
 "定解条件有哪几类? 边界条件为什么都是线性的? 定解条件的条数由什么定?",
 "初始条件 $u(x,0)=\\varphi(x)$ 给初始温度分布. 边界条件三类: Dirichlet (第一类) 给边界温度 $u=g$; Neumann (第二类) 给通过边界的热流 $k\\partial_\\nu{}u=g$, 故 $g<0$ 流出, $g>0$ 流入, $g\\equiv0$ 绝热; Robin (第三类) 给与周围环境的热交换 $k\\partial_\\nu{}u=\\alpha_0(g_0-u)$, 改写为 $\\partial_\\nu{}u+\\alpha(x,t)u=g(x,t)$, $\\alpha=\\alpha_0/k>0$. 三类都只让 $u$ 或其法向导数线性出现, 系数可变但不许含 $u$ 的非线性项.<br><br>条数由方程对该方向的阶数定: 时间一阶给一个初值, 二阶给两个; 空间二阶故两侧边界各一条. 于是热传导是一初值加一边界, 波动是两初值加一边界, 与时间方向的长短无关."),

("pde::1",
 "热传导方程的三类简化各在什么条件下成立? $\\Delta{}u$ 的一维平均解释说明了什么?",
 "其一, 区域足够大而只关心局部温度变化时, 可以忽略边界, 退成初值问题; 其二, 时间足够长且边界条件与源项不依赖时间时, 温度趋于定常分布, 可以忽略时间导数项, 得 Poisson 方程 $-\\Delta{}u=f$, 若 $f\\equiv0$ 则 $\\Delta{}u=0$, $u$ 是调和函数; 其三, 几何特殊时 (细长杆, 薄圆盘) 可忽略某些空间方向, 降低空间维数.<br><br>$\\Delta{}u$ 的一维读法: $u''(x)\\approx\\frac{1}{h^2}\\left(\\frac{u(x+h)+u(x-h)}2-u(x)\\right)$, 即 $\\Delta{}u$ 度量 $u$ 与该点邻域平均值之差. 凹处低于邻域平均 ($\\Delta{}u>0$), 故热方程把温度往平均值推, 这正是不动点式平均的来源.<br><br>同一框架还带出两件事: 反问题 (由某时刻温度反推初始温度, 或由测量定热传导系数) 一般不适定; 布朗运动概率密度满足的正是热方程, 故抛物型与扩散过程同源."),

("pde::1",
 "一维弹性弦振动方程的五条假设各排除什么? 水平方向为什么先定出张力与 $x$ 无关? 竖直方向又怎么得到 $\\rho{}u_{tt}=Tu_{xx}+F$?",
 "五条: 均匀细线 (线密度 $\\rho$ 为常数); 横振 (运动在一平面内, 各点位移与弦平衡位置垂直); 小位移 $|u_x|=o(1)$; 柔软 (弦变形时不抵抗弯曲, 只有切向张力); 伸长与张力服从 Hooke 定律.<br><br>水平方向: $x=a$ 处水平分量 $-T(a)\\cos\\alpha$, $x=b$ 处 $T(b)\\cos\\beta$, 因弦在水平方向没有运动, 合力为零; 由小位移 $\\cos\\alpha=1/\\sqrt{1+u_x^2(a)}\\approx1$, 同理 $\\cos\\beta\\approx1$, 故 $T(a)=T(b)$. 再由微小振动中弦未伸长、张力不随时间变, 得张力是常数 $T$, 方向沿切线.<br><br>竖直方向: 两端竖直分量 $-T\\sin\\alpha\\approx-Tu_x(a,t)$, $T\\sin\\beta\\approx{}Tu_x(b,t)$; 外力线密度 $F$ 给合力 $\\int_a^bF$; 由动量定理, 时间 $[t_1,t_2]$ 内冲量 $\\int_{t_1}^{t_2}\\left(T[u_x(b)-u_x(a)]+\\int_a^bF\\right)dt$ 等于动量增量 $\\int_a^b\\rho[u_t(x,t_2)-u_t(x,t_1)]dx$. 设 $u_{xx},u_{tt},F$ 连续, 用区间与时间段的任意性得 $\\rho{}u_{tt}=Tu_{xx}+F$, 记 $a^2=T/\\rho$, $f=F/\\rho$ 即 $u_{tt}-a^2u_{xx}=f$."),

("pde::1",
 "为什么波动方程的古典解必须 $u\\in{}C^2$? 集中力 $P\\delta(x-x_0)$ 为什么逼出弱解? 光滑性被放弃后, 哪个条件补不上?",
 "波动方程里 $u_{tt}=a^2u_{xx}+f$, 两侧二阶导数存在性互为前提, 放松一处另一处就没有意义; 高维同理 (二维鼓面), 且定解还需初始条件与边界条件. 热方程则不同, 它允许初值间断, 解在 $t>0$ 立刻变光滑.<br><br>集中力没有密度: 在 $x_0$ 两侧取小区间积分再令 $\\varepsilon\\to0$, 含 $u_{tt}$ 的项为 $O(\\varepsilon)$, 只剩 $-a^2[u_x]_{x_0-}^{x_0+}=P$, 故 $u_x$ 有 $P/a^2$ 的跳跃, $u\\notin{}C^1$. 模型本身没错, 是 $u\\in{}C^2$ 这条要求过强, 只能改为弱解: 对方程乘试验函数积分, 把导数移到试验函数上.<br><br>同一件事的另一面是唯一性: 热方程初值问题不给增长条件时解不唯一 (Tikhonov 反例), 弱解则要另加熵条件或粘性解准则. 故“放松光滑性”必须配一条新的唯一性判据, 这条无法由原方程本身补上."),

("pde::1",
 "Picard-Lindelöf 要哪些条件? $\\delta<\\min\\{a,b/M,1/L\\}$ 里三个量各管什么? 只连续时会坏在哪里?",
 "条件: $f$ 在矩形 $R=\\{|x-x_0|\\le{}a,|u-u_0|\\le{}b\\}$ 上连续, 关于 $u$ 满足 Lipschitz 条件 (常数 $L$), 且 $|f|\\le{}M$. 结论: 在 $|x-x_0|\\le\\delta$ 上存在唯一解.<br><br>三个量各管一件事: $a$ 管自变量不越出给定区间; $b/M$ 管解不越出 $u$ 的盒子 (斜率的界乘区间长不能超过盒子高); $1/L$ 管 Picard 迭代是压缩映射 (压缩因子 $L\\delta<1$). 三者取小, 故 $\\delta$ 是局部量.<br><br>只连续时 Peano 定理只给存在: $u'=\\sqrt{|u|}$, $u(0)=0$ 有 $u\\equiv0$ 与 $u=x^2/4$ ($x\\ge0$) 两个解. 缺的正是 Lipschitz: $\\sqrt{|u|}$ 在 $0$ 处斜率无界, 迭代映射不压缩, 唯一性随之丢失."),

("pde::1",
 "为什么解析右端的幂级数解至多一个? $P_m$ 的系数为什么非负且与 $f$ 无关?",
 "$a_k=\\frac{1}{k!}\\left.\\frac{d^ku}{dx^k}\\right|_0$. 由 $u'=f(x,u)$ 逐次求导: $u''=f_x+f_uf$, 一般地 $\\frac{d^mu}{dx^m}=P_m\\left(f,Df,\\cdots,D^{m-1}f\\right)$, $P_m$ 是 $m$ 次多项式, 系数是与 $f$ 无关的非负整数, 由求导的链式法则与加乘组合产生, 不带负号也不带除法.<br><br>于是 $a_k=\\frac{1}{k!}P_k\\left(f(0,0),\\cdots,D^{k-1}f(0,0)\\right)$ 只由 $f$ 在原点处的各阶导数值决定, 逐阶钉死, 故形式幂级数唯一. 具体地 $a_1=f(0,0)$, $a_2=\\frac{1}{2!}\\left(f_x+f_uf\\right)|_{(0,0)}$.<br><br>唯一性只说明形式解唯一, 收敛性要另证, 这正是强函数的用处."),

("pde::1",
 "强函数怎么定义? 它为什么能把“解存在且解析”化成系数比较? 显式强函数构造出什么?",
 "设 $f,F$ 在原点邻域 $C^\\infty$, 对任意多重指标 $\\alpha$ 有 $|D^\\alpha{}f(0)|\\le{}D^\\alpha{}F(0)$ 且 $D^\\alpha{}F(0)\\ge0$, 则称 $F$ 是 $f$ 的强函数, 记 $f\\prec{}F$; 解析情形等价于 $|a_\\alpha|\\le{}b_\\alpha$ 对一切 $\\alpha$.<br><br>作用: 若 $f\\prec{}F$ 且 Cauchy 问题 $U'=F(x,U)$, $U(0)=0$ 有解析解 $U=\\sum{}A_kx^k$, 则原问题也有解析解 $u$, 且 $u\\prec{}U$. 于是原级数的每一项被 $U$ 的项压住, $U$ 收敛就给出 $u$ 的绝对收敛. 存在性与收敛性一并解决.<br><br>构造: 解析的 $f$ 有正数 $M,R$ 使 $f\\prec\\frac{M}{(1-x/R)(1-u/R)}$ (由 $1/(1-z)$ 的系数全为 $1$ 可得). 对应 $U'=\\frac{M}{(1-x/R)(1-U/R)}$, $U(0)=0$ 有显式解 $U=R\\left(1-\\sqrt{1+2M\\ln(1-x/R)}\\right)$, 根号内为 $1+O(x)$, 故它在 $x=0$ 邻域解析."),

("pde::1",
 "一阶方程与方程组用 Cauchy 定理时的非特征条件是什么? Kovalevskaya 型方程组的特征有哪两条? C-K 定理结论是什么?",
 "一阶方程 $a(x,u)u'=f(x,u)$, $u(x_0)=u_0$: 非特征条件 $a(x_0,u_0)\\ne0$, 此时 $a,f$ 解析即可照用. 条件破了有两种典型: 退化方程 $(x-x_0)u'=f(x,u)$ 与奇异方程 $(u-u_0)u'=f(x,u)$. 方程组 $A(x,u)u'=F(x,u)$ 的条件是 $\\det{}A(x_0,u_0)\\ne0$. 几何上 $a\\ne0$ 表示初始曲面不与特征方向相切.<br><br>Kovalevskaya 型方程组的两条特征: 其一, 每个 $u_j$ 关于 $x_n$ 的偏导数已解出, 由关于其余变量的偏导数与 $b_j$ 表示; 其二, 系数 $a_{jik},b_j$ 只依赖初始面 $x_n=0$ 上的变量与未知函数本身, 即 $z=(x_1,\\cdots,x_{n-1},u_1,\\cdots,u_N)$.<br><br>C-K 定理: 若 $a_{jik},b_j$ 在原点实解析, 则该 Cauchy 问题在原点邻域内存在唯一实解析解, 证明与 ODE 情形相同, 用强函数控制级数收敛."),

("pde::1",
 "例 $u_t=u_x+(x-t)u-e^{xt}$, $u(x,0)=x$: 系数是怎么一行一行钉死的? 为什么解恰好是 $xe^{xt}$?",
 "右端关于全部变元实解析, 故局部解析解唯一. 设 $u=\\sum{}c_{ij}x^it^j$. 先由初值定第 $0$ 行: $c_{00}=0$, $c_{10}=1$, $c_{i0}=0$ ($i\\ge2$).<br><br>比较 $x^it^j$ 系数 (用 $e^{xt}=\\sum{}x^kt^k/k!$) 得递推 $(j+1)c_{i,j+1}=(i+1)c_{i+1,j}+c_{i-1,j}-c_{i,j-1}-\\delta_{ij}/i!$, 四项依次来自 $u_x$, $xu$, $-tu$, $-e^{xt}$. 逐行算: $j=0$ 给 $c_{21}=1$, 其余零; $j=1$ 给 $c_{32}=1/2$; $j=2$ 给 $c_{43}=1/6$. 规律是 $c_{ij}=1/j!$ 当 $i=j+1$, 其余为零, 归纳时四条递推逐项消掉.<br><br>形式解 $u=\\sum_j\\frac{x^{j+1}t^j}{j!}$, 相邻项比值 $|xt|/(j+1)\\to0$, 全平面收敛, 故是古典解; 求和得 $u=x\\sum_j(xt)^j/j!=xe^{xt}$. 收敛性在这里是免费的, 因为系数衰减得快."),

("pde::1",
 "C-K 的三条界限是什么? Lewy 算子排除了哪种推广? 为什么它也不能用于初边值问题?",
 "其一, 只是局部结论: 既不排斥同一问题存在非解析解, 也不排斥解析解在离初始面一定距离外失去解析性.<br><br>其二, 解析性脱离物理: 解析解由一点各阶导数决定整体, 描写不了“相互作用不能瞬时实现”的现象; 初边值问题也用不上, 因为初值与边值是独立给出的, 而解析解的边值会被初值锁死.<br><br>其三, Lewy 反例 (1957): $L=\\partial_x+i\\partial_y-2i(x+iy)\\partial_t$ 系数是多项式, 解析性毫无问题, 却存在 $f\\in{}C^\\infty(\\mathbb{R}^3)$ 使 $Lu=f$ 在任何非空开集内都没有局部可积解. 故解析性本身是门槛而非技术假设, 不能减弱成 $C^\\infty$.<br><br>定理可推广到整个初始曲面附近的解析性, 更一般的方程与方程组如何推广则留作问题."),
]


def main():
    col = Collection(COL)
    did = col.decks.id(DECK)
    cards = col.find_cards('deck:"%s"' % DECK)
    if cards:
        n0 = col.get_note(col.get_card(cards[0]).nid)
        model = n0.note_type()
    else:
        model = col.models.current()
        model = col.models.by_name("mdmath") or model
    names = [f["name"] for f in model["flds"]]
    print("模型", model["name"], "字段", names, "现有卡", len(cards))
    if not APPLY:
        print("DRY-RUN:", len(CARDS), "张")
        for i, (tag, f, b) in enumerate(CARDS, 1):
            print("  %2d [%s] %s" % (i, tag, f[:44]))
        col.close(); sys.stdout.flush(); os._exit(0)
    ids = []
    for tag, f, b in CARDS:
        n = col.new_note(model)
        n[names[0]] = f
        n[names[1]] = b
        n.tags = [tag]
        col.add_note(n, did)
        ids.append(n.id)
    print("新增", len(ids))
    cids = [col.db.scalar("select id from cards where nid=?", nid) for nid in ids]
    cids = [c for c in cids if c]
    col.sched.reposition_new_cards(cids, 1, 1, False, False)
    print("排期", len(cids), "张")
    print("牌组卡数", len(col.find_cards('deck:"%s"' % DECK)),
          "全库卡", col.db.scalar("select count(*) from cards"))
    col.close(); sys.stdout.flush(); os._exit(0)


main()

