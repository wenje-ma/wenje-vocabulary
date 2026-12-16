# -*- coding: utf-8 -*-
"""偏微分牌组重建 第二批: 第 1 章 1.3 与 1.4. 默认 dry-run, NEW-PDE2 标记才落库."""
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "NEW-PDE2"))

CARDS = [
("pde::1",
 "一阶拟线性方程与积分曲面是什么? 特征向量场为什么落在解曲面的切平面内?",
 "方程为 $a(x,y,u)u_x+b(x,y,u)u_y=c(x,y,u)$, $a,b,c$ 在 $\\mathbb{R}^3$ 的区域上适当光滑; $a,b$ 不依赖 $u$ 时称半线性. 古典解 $(x,y,u(x,y))$ 构成的曲面称积分曲面或解曲面.<br><br>在解曲面上 $(a,b,c)\\cdot(u_x,u_y,-1)=0$: 左端点积为 $-1$ 的分量恰是方程本身. $(u_x,u_y,-1)$ 是曲面的法向量, 故 $(a,b,c)$ 与法向量垂直, 落在切平面内, 称特征向量场.<br><br>于是方程等价于一条几何条件: 解曲面处处与特征向量场相切. 求曲面变成求这族切线的包络, 这是把偏微分方程降成一族常微分方程的全部理由."),

("pde::1",
 "特征线怎么定义? 参数式与对称式各方便在哪里? 特征投影与特征线的关系是什么?",
 "称常微分方程组 $\\dot{x}=a(x,y,z)$, $\\dot{y}=b(x,y,z)$, $\\dot{z}=c(x,y,z)$ 的解为特征曲线, 对称式写作 $dx/a=dy/b=dz/c$. 参数式带一个自由参数 $\\tau$ 便于提初值; 对称式把 $\\tau$ 消掉, 便于直接积出两个首次积分.<br><br>特征曲线在 $xOy$ 平面上的投影称特征投影, 有时就简称特征线. 二维时特征投影是曲线 $x-cy=C$ 一类, 三维时投影可由两个不变量给出.<br><br>区别的用处: 曲面 $z=u(x,y)$ 单值, 故真正约束方程的是投影; 特征曲线本身在 $\\mathbb{R}^3$ 里, 用来把初值沿 $\\tau$ 搬运."),

("pde::1",
 "为什么积分曲面一定是特征曲线的并? 定理两个方向的证明各靠什么? 两个积分曲面沿曲线相交不相切时, 交线为什么必是特征线?",
 "充分性: 任给 $(x_0,y_0)$, 取过 $(x_0,y_0,u(x_0,y_0))$ 且落在曲面 $\\Sigma$ 上的特征线 $C$, 则 $z(\\tau)=u(x(\\tau),y(\\tau))$, 求导得 $c=u_xa+u_yb$, 令 $\\tau=0$ 即方程在 $(x_0,y_0)$ 成立, 由点的任意性 $u$ 是解.<br><br>必要性: $u$ 是解时, 另取 $(X,Y)$ 满足前两个方程并把 $Z=u(X,Y)$ 代入, 得三者满足与特征线相同的初值问题, 由 ODE 解的唯一性 $z(\\tau)=u(x(\\tau),y(\\tau))$, 故 $C\\subset\\Sigma$.<br><br>推论: 积分曲面是特征曲线的并; 反过来, 若一族特征曲线的并构成 $C^1$ 曲面且可表为 $z=u(x,y)$, 它就是积分曲面. 两个积分曲面沿过某点的特征线相交; 反之若沿一条曲线相交而不相切, 该曲线是两切平面的交线, 方向即特征方向, 故必为特征线."),

("pde::1",
 "Cauchy 问题怎么用特征线解? 三步各做什么? 非特征条件为什么是 Jacobi 行列式?",
 "Cauchy 数据给曲线 $\\Gamma:x=X(s)$, $y=Y(s)$, $z=Z(s)$, 要求解曲面过 $\\Gamma$.<br><br>第一步, 每个 $s$ 解一条特征线, 初值取在 $\\Gamma$ 上: 得 $x(\\tau,s),y(\\tau,s),z(\\tau,s)$, 是一族单参数特征曲线, 关于 $(\\tau,s)$ 是 $C^1$.<br><br>第二步, 把前两式反解 $\\tau,s$ 为 $x,y$ 的函数, 代回第三式得 $u(x,y)$. 能反解的条件是 Jacobi 行列式 $\\Delta(s)=\\partial(x,y)/\\partial(\\tau,s)|_{\\tau=0}=(aY'-bX')(s)\\ne0$; 此时 $\\tau$ 在 $0$ 的邻域内存在光滑反函数, 得 $C^1$ 解且唯一.<br><br>几何意义: $\\Delta\\ne0$ 即 $\\Gamma$ 的切向 $(X',Y')$ 与特征投影方向 $(a,b)$ 不平行, 数据不是沿特征方向铺开的, 故能张成一块曲面."),

("pde::1",
 "例 $cu_x+u_y=0$, $u(x,0)=h(x)$: 为什么解是 $u=h(x-cy)$? 沿特征线 $u$ 为什么不变?",
 "特征方程 $\\dot{x}=c$, $\\dot{y}=1$, $\\dot{z}=0$, 满足初值 $(s,0,h(s))$ 的解为 $x=s+c\\tau$, $y=\\tau$, $z=h(s)$; 由前两式 $s=x-cy$.<br><br>$\\dot{z}=0$ 说明沿特征线 $u$ 取定值, 故 $u(x,y)=h(x-cy)$: 整个波形沿直线 $x-cy=$ 常数平移, 波速 $c$. 从 $xOy$ 平面看, 过 $(x,y)$ 的特征投影是 $x-cy=C$, 其上一点为 $(x-cy,0)$, 于是 $u(x,y)=h(x-cy)$.<br><br>$h\\in{}C^1$ 时是古典解; $h$ 不光滑时奇异性沿特征线传播, 不抹平——与热方程正相反."),

("pde::1",
 "例 $uu_x+u_y=1$, $\\Gamma:x=s$, $y=s$, $z=0$: 消参数得到什么? 为什么只能取负支, 定义域又为什么只到 $x-y>-1/2$?",
 "特征方程 $\\dot{x}=z$, $\\dot{y}=1$, $\\dot{z}=1$, 初值 $(s,s,0)$. 由后两式 $y=s+\\tau$, $z=\\tau$; 代入第一式得 $x=\\tau^2/2+s$.<br><br>消去 $s=y-\\tau=y-z$, 得 $x=z^2/2+y-z$, 即 $z^2-2z-2(x-y)=0$, $z=1\\pm\\sqrt{1+2(x-y)}$.<br><br>由 $u(s,s)=0$ 取负支 $u=1-\\sqrt{1+2(x-y)}$: 正支在 $\\Gamma$ 上给 $1+1=2$, 不合初值. 根号要有意义需 $x-y>-1/2$, 而 $-1/2$ 正是 Jacobi 行列式退化处, 也是 $u_y\\to\\infty$ 处, 故解只在 $\\Gamma$ 的投影 $x=y$ 的一个邻域内是古典解, 不能任意延伸. 非线性方程的解域由特征线开始相交的位置定, 例 1.3.17 的爆破与之同源."),

("pde::1",
 "$\\Delta(s)\\equiv0$ 时 Cauchy 问题的结局由什么决定? 三个例各自的结局为什么不同?",
 "$\\Delta\\equiv0$ 时 $X'/a=Y'/b=:H(s)$; 若问题有古典解, 则沿 $\\Gamma$ 有 $Z'=u_xX'+u_yY'=au_x+bu_y=cH$, 即 $\\Gamma$ 本身是特征线. 于是只有两种结局: $\\Gamma$ 是特征线时有无穷多解; $\\Gamma$ 不是特征线时无解.<br><br>例 1.3.11 ($u_x+u_y=1$, $u|_{x=y}=x$): $(X',Y',Z')=(1,1,1)$ 与 $(a,b,c)=(1,1,1)$ 平行, $\\Gamma$ 是特征线, 对任意 $g\\in{}C^1$ 且 $g(0)=0$, $u=x+g(x-y)$ 都是解.<br><br>例 1.3.12 ($u_x+u_y=u$, $u|_{x=y}=1$): 特征线全落在平面 $x=y$ 内, 投影退化为直线, 但 $(1,1,0)$ 与 $(1,1,1)$ 不平行, $\\Gamma$ 不是特征曲线, 故无解.<br><br>例 1.3.13 ($uu_x+u_y=1$, $\\Gamma:x=s^2/2$, $y=s$, $z=s$): $(X',Y',Z')=(s,1,1)$ 与 $(a,b,c)=(s,1,1)$ 处处平行, 有无穷多解, 直接验证 $u=y$ 与 $u=\\pm\\sqrt{2x}$ 都是; 后者在 $s\\ge0$ 与 $s\\le0$ 两段弧上分别吻合初值, 几何上所有特征线重合为 $\\Gamma$ 本身."),

("pde::1",
 "定理 1.3.14 的两个分支各说什么? 为什么说它与 Jacobi 行列式退化是同一件事?",
 "设 $\\Gamma$ 光滑, $a,b,c\\in{}C^1$. 其一, 若某 $s_0$ 处 $\\Delta(s_0)\\ne0$, 则 Cauchy 问题在对应点邻域内有唯一古典解. 其二, 若 $\\Delta(s_0)=0$: 当 $s_0$ 邻域内恒有 $X'/a=Y'/b=Z'/c$ (数据与特征线重合), 有无穷多解; 当 $s_0$ 处 $X'/a=Y'/b\\ne{}Z'/c$, 无解.<br><br>与 1.3.7 的关系: 那里靠 $\\Delta\\ne0$ 才能把 $(\\tau,s)$ 反解成 $(x,y)$, 从而写出单值曲面; $\\Delta=0$ 时反解失败, 曲面塌成一条曲线. 故两个分支是同一个反函数定理的两面: 前者可解, 后者要么数据本身就是特征线 (无从再定 $u$), 要么数据落在特征投影上却与特征线不平行 (曲面对不上).<br><br>注意这条定理只给局部结论, 解域的大小要由特征线相交的位置定, 例 1.3.9 与 1.3.17 都是如此."),

("pde::1",
 "例 $\\sum{}x_k\\partial_{x_k}u=\\alpha{}u$ 与例 $xu_x+yu_y=(x+y)u$ 的解怎么求? 后者的解为什么不能延拓到原点?",
 "第一例: 特征方程 $\\dot{x}_k=x_k$, $\\dot{z}=\\alpha{}z$, 初值 $x_k=s_k$ ($k\\le{}n-1$), $x_n=1$, $z=h$. 得 $x_k=s_ke^\\tau$, $x_n=e^\\tau$, $z=e^{\\alpha\\tau}h$; 由 $e^\\tau=x_n$, $s_k=x_k/x_n$ 得 $u=x_n^\\alpha{}h(x_1/x_n,\\cdots,x_{n-1}/x_n)$, 即齐次性: 解等于 $\\alpha$ 次齐次函数.<br><br>第二例: 数据 $X=1$, $Y=s$, $Z=1$, $1<s<2$; 特征方程 $\\dot{x}=x$, $\\dot{y}=y$, $\\dot{z}=(x+y)z$ 给 $x=e^\\tau$, $y=se^\\tau$, $\\ln{}z=(1+s)(e^\\tau-1)$. $x>0$ 时 $J=e^{2\\tau}\\ne0$, 消参得 $\\ln{}z=(1+y/x)(x-1)$.<br><br>不可延拓的原因: $\\tau\\to-\\infty$ 时 $J\\to0$, $z\\to{}e^{-(1+s)}$ 虽有限但极限随 $s=y/x$ 变, 原点处无单值极限, 梯度无界. 线性问题也可走投影: 特征投影是过原点的直线 $y=kx$, 沿它 $dz/dx=(1+k)z$, 原点是奇点."),

("pde::1",
 "例 $u_x+u_y=u^2$, $u(0,y)=e^{-y^2}$: 解为什么只在有限时间内存在? 爆破面是什么?",
 "特征方程 $\\dot{x}=1$, $\\dot{y}=1$, $\\dot{u}=u^2$, 初值 $(0,s,e^{-s^2})$; 解得 $x=\\tau$, $y=\\tau+s$, $u=1/(e^{s^2}-\\tau)$ (由 $1/u=1/u_0-\\tau$). 消去参数 $s=y-x$, $\\tau=x$ 得 $u=1/(e^{(y-x)^2}-x)$.<br><br>分母在曲线 $x=e^{(y-x)^2}$ 上为零, $u\\to\\infty$: 该曲线即爆破面. 把 $x$ 看作时间, 方程 $u_x=u^2-u_y$ 的解只在 $x<e^{(y-x)^2}$ 内存在, 之后不再单值.<br><br>机制: $\\dot{u}=u^2$ 的解 $1/u$ 随时间线性递减, 碰到零即爆; 几何上正是特征线开始相交的位置, 与例 1.3.9 的定义域截断同一件事."),

("pde::1",
 "线性方程 $u_t+a(x,t)u_x=f$ 为什么只用特征投影就能解? 相继解哪两个常微分方程?",
 "沿特征投影 $C:x=x(t;c)$ (解 $dx/dt=a$, $x(0)=c$), 令 $U(t)=u(x(t;c),t)$, 则 $dU/dt=u_t+au_x=f(x(t),t)$: 偏微分方程在原特征线上退化成一个常微分方程.<br><br>故解法是相继两个 ODE: 先解 $dx/dt=a$ 得特征投影, 再沿它解 $dU/dt=f$ 得 $U(t;c)$, 最后反解 $c=c(x,t)$ 代入得 $u$. 全程不进入 $\\mathbb{R}^3$, 因为线性 (或半线性) 时 $\\dot{z}$ 已被 $c(x,y,u)$ 给出, 不需要第三个方程.<br><br>例 $u_t+(x+t)u_x+u=x$, $u(x,0)=x$: $x=e^t(1+c)-(1+t)$, $\\dot{U}+U=e^t(1+c)-(1+t)$, $U(0)=c$, 得 $U=\\frac12(c+1)e^t+\\frac12(c-1)e^{-t}-t$; 由 $c=(x+t+1)e^{-t}-1$ 代回得 $u=\\frac12(x+t+1)e^{-2t}-e^{-t}+\\frac12(x+t+1)-t$."),

("pde::1",
 "二阶线性方程的 Cauchy 数据为什么不能任意给? 三个二阶导数的三元方程组是怎么来的? 特征方程怎么读出来?",
 "数据 $u|_C=u_0$, $u_x|_C=p_0$, $u_y|_C=q_0$ 并不独立: 沿 $C$ 求导得 $u_0'=p_0f'+q_0g'$, 这条把三者绑在一起.<br><br>再沿 $C$ 对 $u_x,u_y$ 求导得两个式子, 与方程 $a_{11}u_{xx}+2a_{12}u_{xy}+a_{22}u_{yy}=F$ 联立, 是 $(u_{xx},u_{xy},u_{yy})$ 的三元线性方程组. 要唯一确定这三个二阶导数, 系数行列式须非零.<br><br>该行列式为 $a_{11}g'^2-2a_{12}f'g'+a_{22}f'^2$, 非零时称 $C$ 为非特征曲线; 令它为零的方程即特征方程. 非特征时继续沿曲线求导可定各阶导数, 故数据定住整个解析解; 沿特征曲线时二阶导数不被确定, 数据落在特征曲线上一般无解, 有解也不唯一. 这里的特征曲线正是 1.3 节特征曲线在 $xOy$ 平面上的投影."),

("pde::1",
 "特征方程有哪三种写法? $\\Delta=a_{12}^2-a_{11}a_{22}$ 的三种符号各意味着什么? 特征坐标系怎么取?",
 "参数式: $a_{11}g'^2-2a_{12}f'g'+a_{22}f'^2=0$; 非参数式: $a_{11}(dy)^2-2a_{12}(dx)(dy)+a_{22}(dx)^2=0$; 隐函数式: 若特征线由 $\\phi(x,y)=c$ 给出, 沿它 $\\phi_xdx+\\phi_ydy=0$, 得 $a_{11}\\phi_x^2+2a_{12}\\phi_x\\phi_y+a_{22}\\phi_y^2=0$. 设 $a_{11}\\ne0$ 解出 $dy/dx=\\left(a_{12}\\pm\\sqrt{a_{12}^2-a_{11}a_{22}}\\right)/a_{11}$, 是一阶常微分方程, 变系数时只能局部积出.<br><br>$\\Delta>0$ 有两族实特征线, $\\Delta<0$ 没有实特征线, $\\Delta=0$ 只有一族.<br><br>特征坐标系: 两族特征线 $\\phi_1=c_1$, $\\phi_2=c_2$ 且 $\\nabla\\phi_1,\\nabla\\phi_2$ 线性无关时, 取 $\\xi=\\phi_1$, $\\eta=\\phi_2$, 新坐标下特征线族就是 $\\xi=c_1$ 与 $\\eta=c_2$, 这一步把主部化简成 $u_{\\xi\\eta}$."),

("pde::1",
 "双曲、椭圆、抛物三型怎么判? 为什么双曲与椭圆是开性质而抛物不是? 混合型与退化型又是什么?",
 "在 $(x_0,y_0)$ 处按 $\\Delta=a_{12}^2-a_{11}a_{22}$: 大于零为双曲 (附近两族实特征线), 小于零为椭圆 (无实特征线), 等于零为抛物 (一族实特征线). 若区域中每点同型, 称方程在该区域为该型.<br><br>$\\Delta$ 连续, 某点为严格正或负时邻域内同号, 故双曲与椭圆是开条件; $\\Delta=0$ 是等号, 一点成立推不到邻域, 必须逐点验证, 故抛物不是开性质.<br><br>一个子区域双曲、另一子区域椭圆的称混合型 (如 $yu_{xx}+u_{yy}-u_x=0$, 由 $\\Delta=-y$ 按 $y$ 的正负换型); 一个子区域双曲、其余点抛物的称退化双曲型; 一个子区域椭圆、其余点抛物的称退化椭圆型. 常系数方程在区域中各点同型."),

("pde::1",
 "四个标准型的特征方程与类型各是什么? 抛物型为什么只有一族特征线?",
 "其一, $u_{tt}-a^2u_{xx}=f$: 特征方程 $dx/dt=\\pm{}a$, 两族实特征线 $x\\pm{}at=C$, 双曲型, 通解 $F(x+at)+G(x-at)$.<br><br>其二, $u_t-a^2u_{xx}=f$: 特征方程 $dt/dx=0$, 即 $t=$ 常数这一族, 抛物型. 只有一族是因为 $a_{11}=0$ (对 $t$ 一阶), 判别式退化.<br><br>其三, $u_{xx}+u_{yy}=f$: $\\Delta<0$, 无实特征线, 椭圆型.<br><br>其四, $u_{xy}=f$: 特征方程 $(dx)(dy)=0$, 即 $x=$ 常数与 $y=$ 常数两族, 双曲型. 四个标准型正好对上三类: 波动 (双曲), 热传导 (抛物), Laplace (椭圆), 还有把双曲型直接写成混合导数形式的 $u_{xy}=f$."),

("pde::1",
 "化标准形的步骤是什么? 两个双曲例子化成 $u_{\\xi\\eta}=0$ 后通解怎么写? 混合型那个例子的化简为什么只到主部?",
 "步骤: 解特征方程得特征线族, 各取一个不变量作新坐标, 主部即化为 $u_{\\xi\\eta}$ (双曲) 或 $u_{\\xi\\xi}+u_{\\eta\\eta}$ (椭圆).<br><br>例一 $u_{xx}+2u_{xy}-3u_{yy}=0$: 特征方程 $(dy/dx)^2-2(dy/dx)-3=0$ 给 $dy/dx=3,-1$, 特征线 $y=3x+C_1$, $y=-x+C_2$; 取 $\\xi=y-3x$, $\\eta=y+x$ 得 $u_{\\xi\\eta}=0$, $u=F(y-3x)+G(y+x)$.<br><br>例二 $u_{xx}-2(\\sin{}x)u_{xy}-(\\cos^2x)u_{yy}-(\\cos{}x)u_y=0$: 特征方程 $(dy/dx)^2+2\\sin{}x(dy/dx)-\\cos^2x=0$ 给 $dy/dx=-\\sin{}x\\pm1$, 特征线 $y=x+\\cos{}x+C_1$ 与 $y=-x+\\cos{}x+C_2$; 取 $\\xi=x+y-\\cos{}x$, $\\eta=-x+y-\\cos{}x$ 得 $u_{\\xi\\eta}=0$, 通解 $F(x+y-\\cos{}x)+G(-x+y-\\cos{}x)$.<br><br>例三 $yu_{xx}+u_{yy}-u_x=0$: $\\Delta=-y$, 故 $y<0$ 双曲, $y>0$ 椭圆, $y=0$ 抛物; $y<0$ 时特征方程 $(dx)^2+y(dy)^2=0$ 给 $3x\\pm2(-y)^{3/2}=C$, 取 $\\xi=x-\\frac23(-y)^{3/2}$, $\\eta=x+\\frac23(-y)^{3/2}$, 得 $u_{\\xi\\eta}+\\frac{1}{4(-y)}(u_\\xi+u_\\eta)+\\frac{1}{8(-y)^{3/2}}(u_\\xi-u_\\eta)=0$. $y$ 仍在系数里: 这一变换只把主部对角化, 低阶项与 $y$ 的依赖要另作处理."),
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
            print("  %2d [%s] %s" % (i, tag, f[:40]))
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
