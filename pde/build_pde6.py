# -*- coding: utf-8 -*-
"""重建 第六批: 第 4 章. 默认 dry-run, NEW-PDE6 才落库."""
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "NEW-PDE6"))

CARDS = [
("pde::4",
 "一维波动方程初边值问题要几组数据? 为什么比热方程多一个初速度? 三类边界的力学含义各是什么?",
 "弦振动 $u_{tt}-a^2u_{xx}=f$, 初值给 $u(x,0)=\\phi$ 与 $u_t(x,0)=\\psi$ 两组, 边界给 $Bu=g$.<br><br>方程对时间二阶, 故初值要位移与速度两个; 边界条件个数仍由空间部分的二阶性决定, 与热方程一样是每端一条. 这是\"阶数决定数据条数\"在两处分别生效.<br><br>力学含义: Dirichlet $u=g$ 给定端点位移, $g$ 常数即固定端; Neumann $D_\\nu{}u=g$ 给定端点所受外力 (弦的张力在横向的分量), $g=0$ 即该端不受横向力, 可自由滑动; Robin $D_\\nu{}u+\\alpha{}u=g$ ($\\alpha\\ge0$) 表示端点接在一根弹簧上, $g=0$ 是完全弹性. 边界不同部分允许不同条件.<br><br>注意 Neumann 的物理量: 波动方程里 $D_\\nu{}u$ 与张力横向分量同号, 而热方程里 $D_\\nu{}u$ 与热流反向, 同一个符号在两章的解读差一个负号."),

("pde::4",
 "两端固定的弦怎么分离变量? 时间方程为什么是振荡解? $B_n$ 里的 $L/(an\\pi)$ 从哪来?",
 "$u=\\sum{}T_nX_n$ 代入齐次方程, 逐项分离得 $\\frac{X_n''}{X_n}=\\frac{T_n''}{a^2T_n}=-\\lambda_n$: 空间方程 $X_n''+\\lambda_nX_n=0$, $X_n(0)=X_n(L)=0$, 给 $X_n=\\sin\\frac{n\\pi{}x}{L}$, $\\lambda_n=(n\\pi/L)^2$, $n\\ge1$.<br><br>时间方程 $T_n''+a^2\\lambda_nT_n=0$ 是二阶常系数, 通解 $A_n\\cos(a\\sqrt{\\lambda_n}t)+B_n\\sin(a\\sqrt{\\lambda_n}t)$: 特征根为纯虚, 故振荡不衰减.<br><br>系数由初值定: $T_n(0)=\\phi_n$ 给 $A_n=\\phi_n$; $T_n'(0)=a\\sqrt{\\lambda_n}B_n=\\psi_n$ 给 $B_n=\\frac{\\psi_n}{a\\sqrt{\\lambda_n}}=\\frac{L}{an\\pi}\\psi_n$.<br><br>与热方程的结构差别只在时间方程: 那边是一阶 $T_n'+a^2\\lambda_nT_n=0$ 给指数衰减, 这边二阶给振荡; 后面所有验证与收敛性论证都因这个差别而变难 (没有指数因子帮忙)."),

("pde::4",
 "两端自由的弦解里 $A_0+B_0t$ 这一项什么意思? 为什么会出现随时间线性增长的整体漂移?",
 "特征值问题 $X_n''+\\lambda_nX_n=0$, $X_n'(0)=X_n'(L)=0$ 给 $X_n=\\cos\\frac{n\\pi{}x}{L}$, $\\lambda_n=(n\\pi/L)^2$, 但 $n$ 从 0 起: $\\lambda_0=0$, $X_0=1$.<br><br>零特征值让时间方程退成 $T_0''=0$, 通解 $T_0=A_0+B_0t$; $B_0$ 由初速度的平均定, $B_0=\\frac1L\\int_0^L\\psi$. 于是解里有一项随 $t$ 线性增长.<br><br>物理意义: 两端自由时弦整体可平移, 没有任何机制拉它回平衡; 若初始速度的净冲量 (平均值) 不为零, 质心就匀速漂移.<br><br>这也解释了为什么第二类边界下\"零特征值\"必须处理: 它不是数值上的例外, 而是守恒量的直接体现, 与 Neumann 热方程里解可加任意常数同源."),

("pde::4",
 "非齐次波动方程怎么解? $T_n$ 的方程与解是什么? 非齐次边界情形比热方程多修正什么?",
 "把 $u,f,\\phi,\\psi$ 全按 $\\{X_n\\}$ 展开, 得 $T_n''+a^2\\lambda_nT_n=f_n$, $T_n(0)=\\phi_n$, $T_n'(0)=\\psi_n$; 解为 $T_n=\\phi_n\\cos(a\\sqrt{\\lambda_n}t)+\\frac{\\psi_n}{a\\sqrt{\\lambda_n}}\\sin(a\\sqrt{\\lambda_n}t)+\\frac{1}{a\\sqrt{\\lambda_n}}\\int_0^tf_n(\\tau)\\sin(a\\sqrt{\\lambda_n}(t-\\tau))d\\tau$: 第三项就是 Duhamel 的模态形式.<br><br>结构: 谐振子被外力驱动, 通解加\"源的历史\"卷积, 与 ODE 的常数变易公式完全同形; 差别只在每个模态有不同频率 $a\\sqrt{\\lambda_n}$.<br><br>非齐次边界: 令 $u=v+w$ 消掉边界值, 但 $w$ 进入初值时既要修正位移 $v(x,0)=\\phi-w(x,0)$, 也要修正速度 $v_t(x,0)=\\psi-w_t(x,0)$——热方程只需修正位移一项, 因为那边时间一阶. 这是 4.2.12 角点相容性的来源."),

("pde::4",
 "分离变量级数为什么确实是古典解? 没有指数因子时靠什么得到一致收敛? 相容条件为什么有六条? 与热方程相比假设强在哪?",
 "结论: $\\phi\\in{}C^2$, $\\psi\\in{}C^1$, $\\phi'''\\in{}L^2$, $\\psi''\\in{}L^2$ 且 $\\phi(0)=\\phi(L)=\\phi''(0)=\\phi''(L)=\\psi(0)=\\psi(L)=0$ 时, 级数解属 $C^2([0,L]\\times[0,\\infty))$ 且是古典解.<br><br>热方程靠 $e^{-a^2\\lambda_nt}$ 压住一切多项式增长, 这里 $\\cos,\\sin$ 有界无衰减, 只能靠提高系数衰减阶: 对 $\\phi$ 分部积分三次、对 $\\psi$ 两次, 用端点项消失得 $A_n=-(L/n\\pi)^3a_n$, $B_n=-\\frac1a(L/n\\pi)^3b_n$, 于是 $|u_n|\\le{}C/n^3$, 一阶导 $C/n^2$, 二阶导 $C/n$, 再由 $2|a_nb_n|\\le{}a_n^2+b_n^2$ 与 $1/n\\le\\frac12(1/n^2+1)$、Parseval 把六个级数 (本身, 两个一阶, 三个二阶) 全部一致收敛.<br><br>六条相容条件正是让分部积分的每次端点项都消失: 位移要在两端为零且二阶导也为零 (否则 $\\phi'''$ 的分部积分留下边界项), 速度要在两端为零.<br><br>对比: 热方程只需 $\\phi\\in{}C^1$ 加端点相等等价条件; 波动方程要求到三阶且有 $L^2$ 条件, 且古典解一般也没有更高光滑性——这就是\"不衰减\"的代价."),

("pde::4",
 "驻波是什么? 节点有几个? 基音与泛音在频率和音色上各管什么? 为什么缩短弦长会提高音高?",
 "$u_n=C_n\\sin(\\omega_nt+\\delta_n)\\sin(\\alpha_nx)$, 其中 $\\omega_n=\\frac{an\\pi}{L}=\\frac{n\\pi}{L}\\sqrt{T/\\rho}$ 是本征频率, $\\alpha_n=n\\pi/L$ 是波数. 每个质点在时间上作简谐振动, 频率与位置无关, 故叫驻波: 波形不移动, 只有振幅按位置分布.<br><br>节点: $\\sin(\\alpha_nx)=0$ 给 $x=\\frac{m}{n}L$ ($m=0,\\cdots,n$), 连同两端共 $n+1$ 个; 振幅最大点在 $\\frac{2m-1}{2n}L$. 第 $n$ 个驻波把弦分成 $n$ 段.<br><br>基音 $u_1$ 频率 $\\omega_1=\\frac\\pi{}L\\sqrt{T/\\rho}$, 能量主要集中在它, 决定音调; 泛音 $u_n$ 频率是基音的整数倍 ($\\omega_n=n\\omega_1$), 给出音色. 这是倍频结构, 只在弦这种一维均匀介质里成立.<br><br>音高: $\\omega_1\\propto\\sqrt{T/\\rho}/L$, 故缩短弦长、加大张力、减小线密度都提高音高; 弦长减半频率加倍, 即高八度."),

("pde::4",
 "共振怎么发生? 为什么 $\u03c9=\u03c9_k$ 时会出现 $t\\cos$ 项? 为什么说共振本质上是常微分方程现象?",
 "受周期外力 $A(x)\\sin(\\omega{}t)$ 驱动, 零初值: $T_k$ 满足 $T_k''+\\omega_k^2T_k=A_k\\sin\\omega{}t$. 非共振时解为 $\\frac{A_k}{\\omega_k(\\omega^2-\\omega_k^2)}[\\omega\\sin\\omega_kt-\\omega_k\\sin\\omega{}t]$, 一致有界.<br><br>共振时 $\\omega\\to\\omega_k$, 上式分子分母同时趋于零, 极限给 $\\frac{A_k}{2\\omega_k^2}\\sin\\omega_kt-\\frac{A_k}{2\\omega_k}t\\cos\\omega_kt$: 后一项振幅随 $t$ 线性增长, 解无界.<br><br>机制: 这是 ODE $y''+\\omega^2y=\\sin\\omega{}t$ 的齐次解与特解同频, 需要乘 $t$ 才能得到新解; 常数变易公式在共振点退化的表现就是 $t\\cos$. 偏微分方程没有新机制, 只是把这一现象按各模态的频率逐个复制.<br><br>实践含义: 只有 $\u03c9$ 恰好落在某个 $\\omega_k=k\\pi{}a/L$ 上才共振, 离散的共振频率正是驻波的倍频; 这就是桥梁, 乐器要避开自振频率的原因."),

("pde::4",
 "二维矩形上的波动方程怎么分离? 为什么要分离两次? $\\lambda_{km}$ 与倍频结构有什么关系?",
 "设 $u=R(x,y)T(t)$ 得 $T''/T=(R_{xx}+R_{yy})/R=-\\lambda$; 空间方程 $R_{xx}+R_{yy}+\\lambda{}R=0$ 加四边为零, 再设 $R=X(x)Y(y)$ 得 $X''/X=-(Y''+\\lambda{}Y)/Y=-\\mu$: 两次分离, 最后得到两个一维特征值问题.<br><br>结果 $\\mu_k=(k\\pi/L)^2$, $\\lambda_{km}-\\mu_k=(m\\pi/H)^2$, 故 $\\lambda_{km}=\\pi^2(k^2/L^2+m^2/H^2)$, $R_{km}=\\sin\\frac{k\\pi{}x}{L}\\sin\\frac{m\\pi{}y}{H}$; 时间方程 $T_{km}''+\\lambda_{km}T_{km}=0$ 给 $\\cos\\sqrt{\\lambda_{km}}t$ 與 $\\sin\\sqrt{\\lambda_{km}}t$.<br><br>系数由初值二重展开: $A_{km}=0$ (零初位移), $B_{km}=\\frac{4}{LH\\sqrt{\\lambda_{km}}}\\int_0^L\\int_0^H\\psi\\sin\\frac{k\\pi\\xi}{L}\\sin\\frac{m\\pi\\zeta}{H}$.<br><br>关键: $\\lambda_{km}$ 是两族一维特征值之和, 频率 $\\sqrt{\\lambda_{km}}$ 一般不是基频的整数倍 ($\\sqrt{k^2/L^2+m^2/H^2}$ 与 $\\sqrt{1/L^2+1/H^2}$ 不成整数比), 故高维没有一维那种干净倍频; 只有 $L=H$ 这种对称情形才出现重合频率 (简并), 那时叠加态可以很复杂."),

("pde::4",
 "行波法怎么把波动方程化成可积形式? 通解为什么是两个单向行波之和? 这与有限传播速度什么关系?",
 "特征线 $x\\pm{}at=C$ 给特征坐标 $y=x+at$, $s=x-at$; $u_{tt}-a^2u_{xx}=-4a^2U_{ys}$, 故方程变成 $U_{ys}=0$, 积分两次得 $U=F(y)+G(s)$, 即 $u=F(x+at)+G(x-at)$.<br><br>读法: $F(x+at)$ 在 $x+at$ 取定值时不变, 即沿 $dx/dt=-a$ 运动, 是左行波; $G(x-at)$ 沿 $dx/dt=a$ 运动, 是右行波. 任意解都拆成两个单向波之和, 没有别的成分.<br><br>后果: 信息严格沿特征线走, 不会被抹平, 也不会扩散到特征线外; 这就是有限传播速度的解析根源. 热方程的高斯核处处为正, 同一时刻全空间互相影响, 正相反.<br><br>通解里的 $F,G$ 只用 $C^2$, 不要求解析; 二阶双曲型只要二阶可微就能谈解, 这是双曲型比椭圆型\"宽容\"的地方."),

("pde::4",
 "d'Alembert 公式怎么推? 两个待定函数的初值条件怎么解? 为什么积分下界不影响结果?",
 "代入通解得 $F(x)+G(x)=\\phi(x)$, $aF'(x)-aG'(x)=\\psi(x)$; 第一式求导与第二式联立, 解得 $F'=\\frac{1}{2a}(a\\phi'+\\psi)$, $G'=\\frac{1}{2a}(a\\phi'-\\psi)$, 积分后再组合.<br><br>结果 $u=\\frac12[\\phi(x+at)+\\phi(x-at)]+\\frac1{2a}\\int_{x-at}^{x+at}\\psi(\\zeta)d\\zeta$: 位移项取左右两点值的平均, 速度项取区间上的积分平均.<br><br>积分下界不影响结果: 若写成 $\\int_0^{x+at}-\\int_0^{x-at}$, 两个常数项合起来正好补成 $\\phi(0)$ 对应的常数, 而 $F(0)+G(0)=\\phi(0)$ 已被 $\\phi$ 项吸收. 故公式里的区间写法是唯一干净的写法, 不含任意常数.<br><br>形状: $\\phi$ 的两个特征值被搬到 $(x,t)$, $\\psi$ 的贡献是区间上的累积; 这也说明 $\\phi$ 的间断沿特征线传播而不衰减, 与 4.2.9 的注记一致."),

("pde::4",
 "依赖区域, 影响区域, 决定区域各是什么? 区间 $[x_1,x_2]$ 的决定区域为什么是那个漏斗形? 特征三角形的意义是什么?",
 "$u(x_0,t_0)$ 只读到 $[x_0-at_0,x_0+at_0]$ 上的初值, 这个区间是 $(x_0,t_0)$ 的依赖区域 $D(x_0,t_0)$.<br><br>反过来, $x_0$ 处的初值影响 $\\{(x,t):|x-x_0|\\le{}at\\}$, 是影响区域 $J_{x_0}$; 一段区间的影响区域是 $x_1-at\\le{}x\\le{}x_2+at$ 那条扩张的带.<br><br>决定区域 $F_{[x_1,x_2]}=\\{(x,t):x_1+at\\le{}x\\le{}x_2-at\\}$: 落在这里的点, 其依赖区间整体含于 $[x_1,x_2]$, 故解由这段初值完全决定, 外面的初值传不进来. 它是个向下张开的漏斗, 顶点在 $t$ 轴上方.<br><br>特征三角形 $C(x_0,t_0)=\\{(x,t):|x-x_0|\\le{}a(t_0-t)\\}$: 从 $(x_0,t_0)$ 向后看, 所有能影响它的点是这个三角形的底边到顶点; 能量估计的积分域 (4.3.8 的光锥) 就是它的平移版.<br><br>这三套区域是同一个\"波速有限\"的三种视角: 谁能影响我, 我能影响谁, 谁完全决定我."),

("pde::4",
 "Darboux 问题怎么用行波法解? 两条特征线上的数据怎么接头? $G(0)$ 为什么最后消失?",
 "区域 $0<x<at$, 数据给在两条特征线 $x=0$ 与 $x=at$ 上: $u|_{x=0}=\\phi(t)$, $u|_{x=at}=\\psi(t)$, 相容 $\\phi(0)=\\psi(0)$. 设 $u=F(t+x/a)+G(t-x/a)$.<br><br>$x=0$ 给 $F(t)+G(t)=\\phi(t)$; $x=at$ 给 $F(2t)+G(0)=\\psi(t)$, 即 $F$ 在 $(t+x/a)$ 处的值由 $\\psi$ 在 $\\frac12(t+x/a)$ 处的值给出; 代回第一式解出 $G$, 得 $u=\\phi(t-x/a)+\\psi(\\frac12(t+x/a))-\\psi(\\frac12(t-x/a))$.<br><br>$G(0)$ 在两式中一正一负正好抵消, 与通解可相差一个常数的自由度一致; 这不是巧合, 而是\"$F+G$ 与 $F-G$ 只差常数\"的必然.<br><br>相容条件的作用: 角点 $(0,0)$ 处 $x=0$ 给 $\\phi(0)$、$x=at$ 给 $\\psi(0)$, 两者必须相等, 否则 $u$ 在角点跳跃, 连连续解都没有. 这类\"两特征线各自给数据\"的问题统称 Darboux 问题, 相容条件是唯一性之外必须单独检查的东西."),

("pde::4",
 "Duhamel 齐次化原理说的什么? 求导时上限那一项为什么不出现? 冲量的说法怎么理解?",
 "非齐次方程零初值的解可写成 $u=\\int_0^tw(x,t;\\tau)d\\tau$, $w$ 是齐次方程以 $f(x,\\tau)$ 为瞬时初速度的解 ($w(x,\\tau;\\tau)=0$, $w_t(x,\\tau;\\tau)=f$).<br><br>验证: $u_t=w(x,t;t)+\\int_0^tw_t=0+\\int_0^tw_t$, 上限项因 $w(x,t;t)=0$ 消失; 再求导 $u_{tt}=w_t(x,t;t)+\\int_0^tw_{tt}=\\int_0^tw_{tt}+f(x,t)$, 与 $a^2\\Delta{}u$ 相减正好剩 $f$.<br><br>冲量读法: $\\tau$ 时刻外力给系统一个瞬时速度 $f(x,\\tau)$, 此后系统自行按齐次方程演化; $t$ 时刻看到的是所有 $\\tau<t$ 冲量的叠加, 力一停就只剩惯性. 这与 ODE 的常数变易公式同源, 算子版本是 $u=\\int_0^te^{(t-\\tau)a^2\\Delta}f(\\tau)d\\tau$.<br><br>用途: 只要有一个\"初速度问题\"的公式, 非齐次问题就解决; 这是 4.2.18 推迟势与 4.2.15 Kirchhoff 公式拼装的共同机制."),

("pde::4",
 "一维非齐次初值问题的解怎么拼? 初值的不光滑性怎么传播? 三类非齐次项为何能全部归到初速度上?",
 "解是三项叠加: $\\frac12[\\phi(x+at)+\\phi(x-at)]+\\frac1{2a}\\int_{x-at}^{x+at}\\psi+\\frac1{2a}\\int_0^t\\int_{x-a(t-\\tau)}^{x+a(t-\\tau)}f(\\zeta,\\tau)d\\zeta{}d\\tau$.<br><br>不光滑性 (函数值或某阶导数的间断) 沿特征线 $x\\pm{}at=C$ 传进区域内部, 不衰减, 也不抹平; 这正是 4.2.11 能用奇延拓处理半无界问题的依据.<br><br>三类非齐次项归一: 源项按 Duhamel 变成瞬时初速度; 初始位移问题按 4.2.10 变成速度问题, 因为若 $w$ 以 $\\phi$ 为初速度、零初位移, 则 $u=w_t^\\phi$ 满足 $u(x,0)=\\phi$, $u_t(x,0)=w_{tt}(0)=a^2\\Delta{}w(0)=0$.<br><br>于是求解只需一个\"初速度为数据\"的公式; 高维的 Kirchhoff 与二维 Poisson 公式都是这样由速度项拼出来的."),

("pde::4",
 "半无界问题怎么用延拓处理? 为什么奇延拓给固定端、偶延拓给自由端? $x\\ge{}at$ 与 $x<at$ 两个区域解为什么不同?",
 "$x>0$ 上 $u(0,t)=0$: 把 $\\phi,\\psi$ 奇延拓到全轴, 全轴解限制到 $x\\ge0$ 就是所求. 奇延拓使 $x=0$ 处两半互相抵消, 自动满足 $u(0,t)=0$, 即反射波变号——固定端反射相位反转.<br><br>$u_x(0,t)=0$ 改用偶延拓, 导数在 $x=0$ 两侧符号相反而抵消, 反射不变号.<br><br>$x\\ge{}at$ 时特征三角形整个落在 $x>0$, 边界无影响, 解就是 d'Alembert 公式; $x<at$ 时 $x-at<0$, 必须用延拓值, 得 $u=\\frac12[\\phi(at+x)-\\phi(at-x)]+\\frac1{2a}\\int_{at-x}^{at+x}\\psi$, 是入射波与反射波的叠加.<br><br>非齐次方程时 $f$ 也要作同样的延拓; 三条延拓 (函数, 初值, 源) 必须一致, 否则 $x=0$ 处解不满足边界."),

("pde::4",
 "半无界问题在角点 $(0,0)$ 需要什么相容条件? 三条各对应哪个光滑性等级? 少一条会怎样?",
 "要 $u$ 是古典解, 需逐阶对齐: $u\\in{}C$ 给 $\\phi(0)=g(0)=0$; $u\\in{}C^1$ 给 $\\psi(0)=g'(0)=0$ (或 $\\phi'(0)$ 的去向); $u\\in{}C^2$ 且在内部满足方程, 令 $(x,t)\\to(0^+,0^+)$ 得 $g''(0)-a^2\\phi''(0)-f(0,0)=0$.<br><br>每一条的来源是把内部方程或一阶方程逼近到角点: 位移对齐管连续, 一阶导对齐管 $C^1$, 二阶方程对齐管 $C^2$.<br><br>少一条的后果: 延拓后的函数在角点不满足方程, 解只在 $\\mathbb{R}_+\\times\\mathbb{R}_+$ 的内闭子集上古典, 角点邻域里出现奇性 (典型是弱间断沿特征线发出).<br><br>非齐次边界 $u(0,t)=g(t)$ 时先令 $v=u-g(t)$, 相容条件变成 $\\phi(0)=g(0)$, $\\psi(0)=g'(0)$, $g''(0)-a^2\\phi''(0)=f(0,0)$; 同时方程右端多出 $-g''(t)$."),

("pde::4",
 "三维球对称化为什么能把波动方程化成一维? 球面平均 $U$ 满足什么方程? $(rU)_{tt}=a^2(rU)_{rr}$ 怎么来? $r\\to0$ 那一步给出了什么?",
 "$w=w(r)$ 时 $\\Delta{}w=w_{rr}+\\frac2rw_r$; 令 $v=rw$, 则 $v_{rr}=2w_r+rw_{rr}=r(w_{rr}+\\frac2rw_r)$, $v_{tt}=rw_{tt}$, 故 $w_{tt}=a^2\\Delta{}w$ 等价于 $v_{tt}=a^2v_{rr}$ (在 $r>0$). 这就是球对称解可以当一维问题解的原因.<br><br>对一般解取球面平均 $U(r,t)=\\frac1{4\\pi}\\int_{\\partial{}B_1}u(x+rz,t)dS_z$; $U_r=\\frac{1}{4\\pi{}r^2}\\int_{\\partial{}B_r}\\nu\\cdot\\nabla{}u=\\frac{1}{4\\pi{}r^2}\\int_{B_r}\\Delta{}u=\\frac{1}{4a^2\\pi{}r^2}\\int_{B_r}u_{tt}$, 再对 $r$ 求导得 $(a^2r^2U)_r=r^2U_{tt}$, 整理成 $(rU)_{tt}=a^2(rU)_{rr}$: $\\overline{}U=rU$ 满足一维波动方程.<br><br>边界: $\\overline{}U(0,t)=0$ 由 $u\\in{}C^2$ 时 $rU\\to0$ 给出, 这就是半无界问题的\"固定端\"; 初速度 $\\Psi(r)=\\frac1{4\\pi{}r}\\int_{\\partial{}B_r}\\psi$.<br><br>半无界公式给 $\\overline{}U=\\frac1{2a}\\int_{at-r}^{at+r}\\Psi$, 而 $u(x,t)=\\lim_{r\\to0}\\overline{}U(r,t)/r=\\frac1a\\Psi(at)=\\frac1{4\\pi{}a^2t}\\int_{\\partial{}B_{at}(x)}\\psi$: 求极限把\"球面平均\"变成\"球面上的原函数积分\", 这是 Kirchhoff 公式的速度项."),

("pde::4",
 "Kirchhoff 公式是什么? 位移项怎么由 $w_t^\\phi$ 得到? 为什么三维只读球面而不留尾?",
 "$u=\\frac{1}{4\\pi(at)^2}\\int_{\\partial{}B_{at}(x)}[\\phi(y)+(y-x)\\cdot\\nabla\\phi(y)+t\\psi(y)]dS_y$: 三项分别是位移, 位移的方向导数, 速度.<br><br>速度项来自球面平均的极限; 位移项按 4.2.10 换成 $u=w_t^\\phi$, 其中 $w^\\phi(x,t)=\\frac{t}{4\\pi}\\int_{\\partial{}B_1}\\phi(x+atz)dS_z$; 对 $t$ 求导, 乘积法则给两项, 第二项里 $\\partial_t(at)=a$ 与 $dS$ 的换算合起来恰好把 $\\frac{t}{4\\pi}$ 变成 $\\frac{1}{4\\pi(at)^2}$ 与 $\\frac{at}{4\\pi}$ 的球面形式.<br><br>$(y-x)\\cdot\\nabla\\phi$ 的出现是半径随时间胀大的几何后果: 球面在长大, 读到的 $\phi$ 在球面上移动, 方向导数就是移动速率.<br><br>无尾: 公式只积分球面 $\\partial{}B_{at}$, 球内数据不参与, 所以扰动掠过即过去, 后面归零. 这是奇数维 ($n=3,5,\\dots$) 的特征; 二维要积圆盘, 有尾波."),

("pde::4",
 "Kirchhoff 公式对数据的光滑性要求是什么? 为什么比位移少一阶、比速度多一阶? 紧支初值时解怎么衰减?",
 "$\\phi\\in{}C^3(\\mathbb{R}^3)$, $\\psi\\in{}C^2(\\mathbb{R}^3)$ 时 $u\\in{}C^2(\\mathbb{R}^3\\times[0,\\infty))$ 且是解.<br><br>阶数差的原因在公式形状: $\\phi$ 被求过一次方向导数 (球面上的 $(y-x)\\cdot\\nabla\\phi$), 故 $\\phi$ 要比 $c^3$ 才够两次求导; $\\psi$ 只在球面上作积分, 求二阶导时降一档, $C^2$ 就够. 这与一维 d'Alembert 公式要求 $\\phi\\in{}C^2$ , $\\psi\\in{}C^1$ 同一规律: 位移项含求导, 速度项只含积分.<br><br>衰减: $\\phi,\\psi$ 紧支时 $|u|\\le{}Ct^{-1}$. 依据是球面积分: 半径 $at$ 涨大后球面只有一小段掠过支撑, 球面积分 $O(1)$, 公式里再除以 $(at)^2$ 乘以 $at$ 得 $O(1/t)$. 三维的这种 $1/t$ 衰减是能量在膨胀球面上摊薄的结果, 与二维的 $1/\\sqrt{t}$ 不同."),

("pde::4",
 "推迟势怎么得到? 换元 $r=a(t-\\tau)$ 起什么作用? 为什么叫\"推迟\"?",
 "三维非齐次零初值: 由 Duhamel 把 $f(y,\\tau)$ 当 $\\tau$ 时刻的瞬时速度, 每份冲量按球面积分演化, 半径 $a(t-\\tau)$, 叠加得 $u=\\int_0^t\\frac{1}{4\\pi{}a^2(t-\\tau)}\\int_{\\partial{}B_{a(t-\\tau)}(x)}f(y,\\tau)dS_y{}d\\tau$.<br><br>换元 $r=a(t-\\tau)$, $d\\tau=-dr/a$, $\\frac{1}{4\\pi{}a^2(t-\\tau)}=\\frac{1}{4\\pi{}ar}$, 两层 (球面加径向) 并成体积分 $dS\\,dr=dy$, 得 $u=\\frac{1}{4\\pi{}a^2}\\int_{B_{at}(x)}\\frac{f(y,t-|y-x|/a)}{|y-x|}dy$.<br><br>$推迟$: $t$ 时刻 $x$ 处读的是 $|y-x|/a$ 之前的源, 滞后量正是信号走完这段距离所需时间; 源的贡献沿特征锥面由外向内传, 越远的点越晚到.<br><br>分母 $|y-x|$ 是几何衰减: 点源的能量摊在半径 $r$ 的球面上, 振幅按 $1/r$ 降, 与 $\\Gamma$ 的 $|x|^{2-n}$ 同源."),

("pde::4",
 "二维初值问题怎么由三维降维得到? 球面投影成圆盘时面元怎么变? 积分域和权重与三维差在哪?",
 "把二维问题看成与 $x_3$ 无关的三维问题: $\\tilde\\phi(x)=\\phi(x_1,x_2)$, 三维解若与 $x_3$ 无关, 其在 $x_3=0$ 上的限制就是二维解.<br><br>$\\partial{}B_{at}(\\tilde{}x)$ 投影到平面是圆盘 $B_{at}(x)$, 上下两片重合, 面元满足 $\\frac{\\sqrt{(at)^2-y_1^2-y_2^2}}{at}d\\tilde{}S=dy_1dy_2$, 故球面积分变成 $2at\\int_{B_{at}}\\frac{\\psi}{\\sqrt{(at)^2-|y-x|^2}}dy$: 因子 $2at$ 与分母的根号正是\"球面压成圆盘\"的 Jacobi.<br><br>代进 Kirchhoff 得二维 Poisson 公式 $u=\\frac{1}{2\\pi{}a}(\\frac{\\partial}{\\partial{}t}\\int_{B_{at}}\\frac{\\phi}{\\sqrt{(at)^2-|y-x|^2}}dy+\\int_{B_{at}}\\frac{\\psi}{\\sqrt{\\cdot}}dy)$, 通分后 $u=\\frac{1}{2\\pi{}at}\\int_{B_{at}}\\frac{\\phi+(y-x)\\cdot\\nabla\\phi+t\\psi}{\\sqrt{(at)^2-|y-x|^2}}dy$.<br><br>差别: 积分域是圆盘 (面积) 而非球面, 权重在边界 $|y-x|=at$ 处发散但可积; 多出的方向导数与三维同源, 都是半径胀大带出的. 降维法把\"球面\"读成\"两个重合的圆盘\", 全部差别就在这一个 Jacobi 因子."),

("pde::4",
 "二维与三维的依赖区域各是什么? 为什么二维叫柱面波? 锥角 $\u03b8$ 怎么读?",
 "二维由 Poisson 公式, $u(x_0,t_0)$ 依赖闭圆盘 $B_{at_0}(x_0)$ 内的全部初值; 决定区域是后向特征锥 $\\{|x-x_0|\\le{}a(t_0-t), 0\\le{}t\\le{}t_0\\}$, 点 $x_0$ 的影响区域是前向特征锥 $\\{|x-x_0|\\le{}at\\}$.<br><br>三维由 Kirchhoff 公式, 只依赖球面 $\\partial{}B_{at_0}(x_0)$ 上的初值, 球内其余点不参与; 后向锥形式相同, 其边界 $|x-x_0|=a(t_0-t)$ 是特征锥面, 截面锥角满足 $\\tan\\theta=a$.<br><br>柱面波这个名字: 二维扰动在空间中形成的是柱面, 截面是圆, 取一个截面看就是圆盘扩张; 三维是球面.<br><br>差别只在积分域: 圆盘 vs 球面. 这一条差别决定了 4.2.21 的后阵面有无, 也是降维法在公式层面体现出来的唯一区别."),

("pde::4",
 "Huygens 原理与波的弥散各指什么? 三维为什么过境即归零? 二维为什么拖尾不散?",
 "初始扰动支在有界 $\\Omega$, $d=\\operatorname{dist}(x_0,\\Omega)$, $D=\\sup|y-x_0|$. 三维: $t<d/a$ 时为零 (未到), $d/a<t<D/a$ 时受影响, $t>D/a$ 时又为零 (已过): 前后阵面都清晰, 称为 Huygens 原理或无后效.<br><br>二维: $t<d/a$ 时为零, 但 $t>d/a$ 之后一般一直受影响, 只有前阵面没有后阵面, 称波的弥散.<br><br>几何原因: 三维读球面, 球面涨大后掠过支撑就离开, 后面再没有东西可读; 二维读圆盘, 圆盘只增不减, 一次进门的扰动永远留在盘内.<br><br>现实对应: 说话在三维空气中清晰, 前后阵面分明; 水面波是二维的, 扔石头后涟漪持续扩散, 拖尾不断, 这正对应 $1/\\sqrt{t}$ 的缓慢衰减."),

("pde::4",
 "波动方程的能量怎么定义? 乘 $2u_t$ 后边界项为什么消失? 第一边值的能量估计长什么样?",
 "$E(t)=\\int_\\Omega(u_t^2+a^2|\\nabla{}u|^2)dx$: 动能 ($u_t$ 是速度) 加形变能 ($a^2|\\nabla{}u|^2$ 是弦的拉伸).<br><br>方程乘 $2u_t$ 积分, $2\\int{}u_tf=\\frac{d}{dt}\\int(u_t^2+a^2|\\nabla{}u|^2)$; 分部积分出的边界项 $u_tD_\\nu{}u$ 因 $u|_{\\partial\\Omega}=0$ 给 $u_t|_{\\partial\\Omega}=0$ 而消失.<br><br>于是 $E'(t)=2\\int{}u_tf\\le\\int(u_t^2+f^2)\\le{}E(t)+\\int{}f^2$, 由 Gronwall 得 $E(t)\\le{}E(0)e^t+\\int_0^t\\int{}e^{t-s}f^2$, $E(0)=\\int(\\psi^2+a^2|\\nabla\\phi|^2)$.<br><br>三个要点: 乘子取 $2u_t$ 是为了让左边成为全导数; 第一边值使边界项为零, 第三边值时该项会留下边界势能 (4.3.5); $f=0$ 时 $E'=0$ 精确守恒, 不必经 Gronwall."),

("pde::4",
 "为什么要再估计 $E_0=\\int{}u^2$? 它满足什么不等式? 两条估计合起来怎么给唯一性与稳定性?",
 "$E$ 只控 $u_t$ 与 $\\nabla{}u$, 不控 $u$ 本身; 而 $\\int{}u^2$ 与 $E$ 合起来才是完整的 $H^1$ 型范数.<br><br>$E_0'=2\\int{}uu_t\\le\\int(u^2+u_t^2)\\le{}E_0+E$, 故 $E_0(t)\\le{}E_0(0)e^t+\\int_0^te^{t-s}E(s)ds$; 把 $E$ 的估计代入并交换积分次序, 得 $E_0(t)\\le(E_0(0)+tE(0))e^t+\\int_0^t\\int(t-\\tau)e^{t-\\tau}f^2$.<br><br>两条合称能量不等式; 右端只含初值与 $f$ 的 $L^2$ 模, 与解本身无关, 这就是先验估计.<br><br>唯一性: 差解 $w$ 齐次且零初值, $E(0)=0$ 给 $E\\equiv0$, 即 $w_t=0$, $\\nabla{}w=0$; 于是 $w$ 只依赖 $t$, 再由零初位移得 $w=0$.<br><br>稳定性: 令 $\\epsilon^2$ 控制右端, 取 $\\delta$ 足够小; 三档数据 ($\\phi^2+\\psi^2+a^2|\\nabla\\phi|^2$, $f^2$) 各配一个系数, 与 4.3.4 的 $\\delta$ 定义一致.<br><br>注意 $e^t$ 因子: 它使估计在长时间上松, 但有限时间上足够; 这条型与热方程的区别是没有真正的耗散, 能量只是被边界与源左右."),

("pde::4",
 "第三边值的能量为什么多一项边界势能? 该项为什么要求 $\\sigma>0$? 若 $\\sigma<0$ 会怎样?",
 "乘 $2u_t$ 分部积分后边界项 $u_tD_\\nu{}u$ 不消失, 用 $D_\\nu{}u=-\\sigma{}u$ 换成 $-\\sigma{}uu_t$, 恰好是 $\\frac{d}{dt}(\\frac{a^2\\sigma}2\\int_{\\partial\\Omega}u^2)$.<br><br>故 $E(t)=\\frac12\\int(u_t^2+a^2|\\nabla{}u|^2)+\\frac{a^2\\sigma}2\\int_{\\partial\\Omega}u^2$ 守恒: 除动能与形变能外, 还有一部分能量存在边界上 (弹簧的弹性势能).<br><br>$\\sigma>0$ 才能保证这一项非负, 从而 $E$ 是范数的平方, 能控制解; $\\sigma<0$ 时这个量仍守恒但不是正定, 不能作为先验估计的模, 边界相当于负刚度的\"吸能\"装置, 可能使解增长.<br><br>结构对照: 第一边值边界固定, 边界项为零; 第三边值边界可动, 能量在内部与边界之间来回转移; 第二边值时 $\\sigma=0$, 边界项为零但零特征值使解带常数自由度."),

("pde::4",
 "耗散边界怎么给能量单调性? 为什么只得到单调没得到速率? 端点条件在哪一步进入?",
 "一维 $u(0,t)=0$, $u_x(1,t)+cu_t(1,t)=0$ ($c>0$), $E=\\frac12\\int_0^1(u_t^2+u_x^2)$. 求导并用方程换 $u_{tt}$: $E'=\\int(u_tu_{tt}+u_xu_{xt})=\\int(u_tu_{xx}+\\partial_x(u_xu_t)-u_{xx}u_t)=(u_xu_t)|_0^1=-cu_t^2(1,t)\\le0$.<br><br>两个端点各管一项: $x=0$ 处 $u_t=0$ 使那里边界项为零; $x=1$ 处 $u_x=-cu_t$ 使剩下那一项变成 $-cu_t^2$. 若右端也是固定端, 两项都为零, 能量精确守恒.<br><br>为什么只有单调: 这一步只把 $E'$ 写成端点速度的平方, 没有把端点速度用能量本身控制; 要得到速率必须再引入一个与 $E$ 同阶的辅助量, 见乘子法.<br><br>物理: $c$ 是阻尼系数, 能量流失率正比于端点速度的平方, 与力学中的黏性阻尼同形."),

("pde::4",
 "乘子 $xu_x$ 怎么给出指数衰减? $e(t)=\\int{}xu_xu_t$ 为什么与 $E$ 同阶? $\\beta$ 为什么要取小于 $2c/(1+c^2)$?",
 "用 $xu_x$ 乘方程积分, 得 $e'(t)=\\frac x2(u_t^2+u_x^2)|_0^1-E(t)=\\frac{1+c^2}2u_t^2(1,t)-E(t)$, 其中用了两端条件 $u_t(0,t)=0$ 与 $u_x(1,t)=-cu_t(1,t)$.<br><br>$|e(t)|\\le\\int|u_tu_x|\\le\\frac12\\int(u_t^2+u_x^2)=E(t)$: 用 $2|ab|\\le{}a^2+b^2$, 故 $e$ 与 $E$ 同阶, 可以拿它作\"修正能量\".<br><br>令 $\\overline{}E=E+\\beta{}e$, $\\beta\\in(0,1)$, 则 $(1-\\beta)E\\le\\overline{}E\\le(1+\\beta)E$; 求导得 $\\overline{}E'=-cu_t^2(1,t)+\\frac{\\beta(1+c^2)}2u_t^2(1,t)-\\beta{}E$.<br><br>$\\beta<\\frac{2c}{1+c^2}$ 使端点速度那一项的系数为负, 整块消掉, 只剩 $-\\beta{}E\\le-\\frac{\\beta}{1+\\beta}\\overline{}E$, Gronwall 给 $\\overline{}E\\le\\overline{}E(0)e^{-\\frac\\beta{1+\\beta}t}$, 夹回得 $E(t)\\le\\frac{1+\\beta}{1-\\beta}e^{-\\frac\\beta{1+\\beta}t}E(0)$.<br><br>要点: 乘子的作用是把边界耗散\"搬\"进能量导数, 代价是常数 $\\frac{1+\\beta}{1-\\beta}$ 与速率 $\\frac\\beta{1+\\beta}$ 都不是最优; 若 $c$ 很小, $\\beta$ 也只能很小, 衰减率随之变慢, 这与物理直觉一致."),

("pde::4",
 "全空间初值问题的能量为什么要取在光锥上? 锥面项怎么配成完全平方? 为什么这个选择是唯一可行的?",
 "取 $\\Omega_R^t=\\{|x|\\le{}R-at\\}$, $E(t)=\\int_{\\Omega_R^t}(u_t^2+a^2|\\nabla{}u|^2)$. 积分域上界 $R-at$ 随 $t$ 收缩, 求导时多出一个锥面项 $-a\\int_{|x|=R-at}(u_t^2+a^2|\\nabla{}u|^2)dS$.<br><br>另一处也出锥面项: 把体积项 $2\\int(u_tu_{tt}+a^2\\nabla{}u\\cdot\\nabla{}u_t)$ 分部积分后, 内边界就是锥面, 给 $+2a^2\\int{}u_tD_\\nu{}u$ (这里 $\\nu$ 是锥面外法向, 指向球心).<br><br>两项合并: $-a\\int(u_t^2-2au_tD_\\nu{}u+a^2|\\nabla{}u|^2)=-a\\int(u_t-aD_\\nu{}u)^2\\le0$: 完全平方, 因为锥面收敛速度恰好是波速 $a$, 这个数字不是猜的.<br><br>为什么必须光锥: 固定区域上积分的锥面项无法配平方, 一般不为负; 而光锥的收缩速度与波速相等, 才让两项系数对齐. 这就是\"特征速度\"在能量方法里的角色.<br><br>剩下的 $2\\int{}u_tf\\le{}E+\\int{}f^2$ 给 Gronwall, 形状与 4.3.1 完全一致, 只是积分域随时间变."),

("pde::4",
 "初值问题的 $E_0$ 估计与唯一性怎么陈述? 为什么只能逐锥陈述而没有整体界?",
 "$E_0=\\int_{\\Omega_R^t}u^2$, 求导时锥面项 $-a\\int_{|x|=R-at}u^2\\le0$ 直接舍去 (本身非正), 得 $E_0'\\le{}E_0+E$, 故 $E_0(t)\\le(E_0(0)+tE(0))e^t+\\int_0^t\\int_{\\Omega_R^s}(t-s)e^{t-s}f^2$.<br><br>唯一性: 差解齐次零初值, $E(0)=E_0(0)=0$ 给 $E=E_0=0$, 故 $u=0$.<br><br>稳定性: 给定 $T$, 对任意 $\\epsilon$ 取 $\\delta$, 使 $\\int_{\\mathbb{R}^n}(\\phi^2+\\psi^2+a^2|\\nabla\\phi|^2)<\\delta$, $\\int_0^T\\int_{\\Omega_R^t}f^2<\\delta$ 时对一切 $t\\le{}T$ 有 $\\int_{\\Omega_R^t}(u^2+u_t^2+a^2|\\nabla{}u|^2)<\\epsilon^2$.<br><br>逐锥的原因: 全空间没有固定区域, 能量会被\"漏\"到锥外, 单靠能量不能控制远处; 只有把 $R$ 取到 $at_{max}$ 之外, 锥才包住关心的点, 才得到整体结论.<br><br>这也正是有限传播速度的定量表达: 锥外的东西对锥内无影响, 所以估计只需在锥上做."),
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


