# -*- coding: utf-8 -*-
"""重建 第五批: 第 3 章. 默认 dry-run, NEW-PDE5 才落库."""
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "NEW-PDE5"))

CARDS = [
("pde::3",
 "柱形区域与抛物边界怎么定义? 上底为什么不算抛物边界? 这一点影响哪些结论?",
 "$Q_T=\\{(x,t):x\\in\\Omega, 0<t\\le{}T\\}$; 抛物边界 $\\partial_pQ_T=Q_0\\cup{}S_T$, 其中 $Q_0=\\Omega\\times\\{0\\}$, $S_T=\\partial\\Omega\\times[0,T]$.<br><br>上底 $\\Omega\\times\\{T\\}$ 不属于抛物边界: 热方程只对时间一阶, 信息从 $t=0$ 与侧边单向流入, $t=T$ 那层没有\"数据进不来\"的问题.<br><br>后果: 极值原理与最大模估计里的\"边界\"一律指 $\\partial_pQ_T$, 最大值可落在 $t=T$ 的内部而上底不必检查; 若误把上底算进去, 唯一性与估计的形式都会变.<br><br>与椭圆情形对照: 椭圆没有时间方向, 整个边界都是数据入口; 抛物型有时间箭头, 边界因此缺一块."),

("pde::3",
 "初值问题与初边值问题怎么叙述? $C^{2,1}$ 是什么空间? 三类边界条件在热传导里的物理含义各是什么?",
 "初值问题: $\\mathbb{R}^n_T$ 上 $u_t-a^2\\Delta{}u=f$, $u(x,0)=\\phi$; 初边值问题: $Q_T$ 上再加 $Bu=g$ 于 $S_T$.<br><br>$C^{2,1}(Q_T)=\\{u\\in{}C^0(\\overline{Q_T}):u_t,D^2u\\in{}C^0(Q_T)\\}$: 时间一阶, 空间二阶, 恰好是方程要求的阶数; 一般解在 $t=0$ 只连续, 内部才光滑.<br><br>三类边界: Dirichlet $u=g$ 给边界温度, $g$ 常数即恒温; Neumann $D_\\nu{}u=g$ 给热通量, $g<0$ 流出, $g>0$ 流入, $g\\equiv0$ 绝热; Robin $D_\\nu{}u+\\alpha{}u=g$, $\\alpha\\ge0$ 是与环境的换热强度.<br><br>边界不同部分可以取不同条件, 这正是 3.2 节要处理九种组合的原因."),

("pde::3",
 "Tikhonov 反例说明什么? 反例怎么构造? 为什么必须加增长条件?",
 "反例: $u_t-u_{xx}=0$ 于 $\\mathbb{R}\\times\\mathbb{R}^+$, $u(x,0)=0$, 却有非零解, 且 $|x|\\to\\infty$ 时快速增长.<br><br>取 $\\psi(t)=e^{-1/t^2}$ ($t>0$), $=0$ ($t\\le0$): 它在 $0$ 处所有阶导数都为零. 令 $u=\\sum_{n\\ge0}\\psi^{(n)}(t)\\frac{x^{2n}}{(2n)!}$: 逐项求 $u_{xx}$ 恰好把 $\\frac{x^{2n}}{(2n)!}$ 换成 $\\frac{x^{2(n-1)}}{[2(n-1)]!}$, 与 $u_t$ 对齐, 故 $u_{xx}=u_t$; 初值由 $\\psi^{(n)}(0)=0$ 保证为零.<br><br>机制的要点: 初值相同但解不同, 说明没有增长控制时唯一性失效. 级数在 $|x|$ 大时迅速增大, 正是逃出\"合适函数类\"的方式.<br><br>结论: 讨论唯一性必须锁定增长条件 (有界, 或 $e^{A|x|^2}$ 一类), 后文的极值原理与 Fourier 解都在这个前提下工作."),

("pde::3",
 "常微分方程组的正交分解怎么做? 它与分离变量法是什么关系?",
 "$\\dot{}u=Au$ ($A$ 实对称) 的特征向量 $v_1,v_2$ 构成正交基; 把 $u=c_1v_1+c_2v_2$ 代入, 用 $Av_i=\\lambda_iv_i$ 得 $c_1'v_1+c_2'v_2=\\lambda_1c_1v_1+\\lambda_2c_2v_2$; 再与 $v_i$ 作内积, 正交性把耦合拆成两个独立方程 $c_i'=\\lambda_ic_i$.<br><br>初值展开成 $c_i(0)=\\langle{}v_i,u_0\\rangle/\\langle{}v_i,v_i\\rangle$, 即正交投影分量, 于是 $u(t)=\\sum_i\\frac{\\langle{}v_i,u_0\\rangle}{\\langle{}v_i,v_i\\rangle}e^{\\lambda_it}v_i$.<br><br>关系: 分离变量法就是把这一过程搬到函数空间, 特征函数系替代特征向量, 内积由积分给出, 投影系数就是 Fourier 系数, 指数因子 $e^{\\lambda_it}$ 换成 $e^{-a^2\\lambda_nt}$.<br><br>记住这条类比, 3.2 全节的动机就齐了: 一切都在问\"特征函数系是否构成正交基\"."),

("pde::3",
 "正交系与完备性怎么定义? 五个常见正交系里哪两个不完备、为什么? 复情形内积怎么定义?",
 "$\\int_a^b{}fg=0$ 称正交; 两两正交的函数系称正交系; 若 $\\int{}f\\phi_n=0$ 对一切 $n$ 逼出 $f$ 几乎处处为零, 则完备: 完备正交系就是 $L^2$ 的正交基.<br><br>五个系: $\\{1,\\cos{}x,\\sin{}x,\\cdots\\}$ 是 $[-\\pi,\\pi]$ 的基; $\\{1,\\cos\\frac{\\pi{}x}{L},\\cdots\\}$ 与 $\\{\\sin\\frac{\\pi{}x}{L},\\cdots\\}$ 在 $[-L,L]$ 上只是正交系, 不完备——单独取余弦丢掉所有奇函数, 单独取正弦丢掉偶函数与常数, 它们张成的只是 $L^2(-L,L)$ 的一半; 同样这两族在 $[0,L]$ 上都完备, 因为半区间上奇偶性不再是对称约束.<br><br>复情形 $\\langle{}f,g\\rangle=\\int{}f\\overline{g}dx$, $\\{e^{ikx}\\}_{k\\in\\mathbb{Z}}$ 是复 $L^2([-\\pi,\\pi])$ 的正交基.<br><br>教训: 同一族函数在不同区间上完备性不同, 边界条件决定的区间就是判据的一半."),

("pde::3",
 "正交展开与 Parseval 等式怎么表述? 收敛是哪种收敛? $f_n$ 的几何含义是什么?",
 "完备正交系下 $f\\sim\\sum_nf_n\\phi_n$, 其中 $f_n=\\langle\\phi_n,f\\rangle/\\langle\\phi_n,\\phi_n\\rangle=\\frac{1}{\\|\\phi_n\\|_2^2}\\int\\phi_nf$, 且 $\\lim_{m}\\int|f-\\sum_{n\\le{}m}f_n\\phi_n|^2=0$: 收敛是 $L^2$ 收敛, 不是逐点.<br><br>Parseval: $\\int|f|^2=\\sum_n|f_n|^2\\|\\phi_n\\|_2^2$: 能量守恒, 展开不丢信息.<br><br>$f_n$ 就是 $f$ 在 $\\phi_n$ 上的正交投影系数, 与欧氏空间用正交基表示向量完全一样; 三个完备基分别给出 $[-\\pi,\\pi]$ 的 Fourier 级数与 $[0,L]$ 的余弦, 正弦级数.<br><br>实用约定: 以后一律写形式解, 把 $\\sim$ 写成 $=$, 收敛性最后用 3.2.20 那类定理补."),

("pde::3",
 "齐次方程加齐次第一类边界怎么分离变量? 为什么比值必为常数? 分离后得到哪两个方程?",
 "设 $u=\\sum_nT_n(t)X_n(x)$, 代入 $u_t-a^2u_{xx}=0$ 得 $\\sum_n(T_n'X_n-a^2T_nX_n'')=0$; 若逐项可取分离形式 $T_n'X_n=a^2T_nX_n''$ 且 $X_n(0)=X_n(L)=0$, 则 $\\frac{X_n''}{X_n}=\\frac{T_n'}{a^2T_n}$.<br><br>左端只依赖 $x$, 右端只依赖 $t$, 由 $x,t$ 的任意性二者只能是同一个常数, 记作 $-\\lambda_n$. 这是分离变量的全部逻辑: 一个等式拆成两个单变量方程.<br><br>于是 $X_n''+\\lambda_nX_n=0$, $X_n(0)=X_n(L)=0$; $T_n'+a^2\\lambda_nT_n=0$. 时间方程一阶, 解是 $e^{-a^2\\lambda_nt}$: 只要有 $\\lambda_n>0$, 解随时间指数衰减.<br><br>下一步的问题全在空间方程: 它有没有足够多的特征函数张成整个 $\\phi$ 所在的空间."),

("pde::3",
 "Sturm–Liouville 特征值问题怎么提? 方法最后归结为哪个问题? 为什么 $\\lambda>0$ 时解是振荡的?",
 "两端固定: $X''+\\lambda{}X=0$ 于 $(0,L)$, $X(0)=X(L)=0$. 一般形式: $X''+\\lambda{}X=0$, $-\\alpha_1X'(0)+\\beta_1X(0)=0$, $\\alpha_2X'(L)+\\beta_2X(L)=0$, $\\alpha_i,\\beta_i\\ge0$, 且每端 $\\alpha+\\beta>0$. $\\lambda$ 是特征值, 非零解 $X_\\lambda$ 是特征函数.<br><br>若 $\\{X_n\\}$ 是正交基, 则 $\\phi=\\sum\\phi_nX_n$, 由初值得 $T_n(0)=\\phi_n$, 时间方程 $T_n'+a^2\\lambda_nT_n=0$ 的唯一解是 $\\phi_ne^{-a^2\\lambda_nt}$.<br><br>于是整个方法归结为一个问题: 边值问题是否产生正交基.<br><br>$\\lambda>0$ 时记 $\\mu=\\sqrt\\lambda$, 解为 $\\sin\\mu{}x,\\cos\\mu{}x$ 的组合, 空间振荡; 边界条件把 $\\mu$ 离散化, 这正是\"能级\"式的结构 (对比 Schrödinger)."),

("pde::3",
 "特征值为什么非负实数? 什么时候出现零特征值, 对应什么特征函数? 不同特征值的特征函数为什么正交?",
 "非负: 以 $X_\\lambda$ 乘方程积分, 分部积分得 $\\lambda\\int|X|^2=\\int|X'|^2-XX'|_0^L$; 用边界条件 $\\alpha_i,\\beta_i\\ge0$ 把端点的 $XX'$ 换成 $\\frac{\\alpha{}|X'|^2+\\beta|X|^2}{\\alpha+\\beta}$, 符号配好后右端是三项非负之和, 故 $\\lambda\\ge0$; $\\lambda=0$ 当且仅当 $X'\\equiv0$ 且 $\\beta_1=\\beta_2=0$, 即两端都是第二类边界, 特征函数为常数 1.<br><br>正交: 两式相减得 $(\\lambda-\\mu)\\int{}X_\\lambda{}X_\\mu=\\int(X_\\lambda{}X_\\mu''-X_\\mu{}X_\\lambda'')=\\int{}W'=W(L)-W(0)$, $W$ 是 Wronskian; 每个端点处两行 $(X,X')$ 由同一条边界条件线性相关, 故 $W(0)=W(L)=0$, 于是 $(\\lambda-\\mu)\\int{}X_\\lambda{}X_\\mu=0$, $\\lambda\\ne\\mu$ 给正交.<br><br>要点: 两条性质都只用\"边界条件写在端点且系数非负\"这一结构, 九种组合通用."),

("pde::3",
 "特征值序列为什么严格递增趋于无穷? 九种边界组合各给什么结果? 后五种为什么没有解析式?",
 "前四种可显式: 两端第一类给 $\\lambda_n=(n\\pi/L)^2$, $X_n=\\sin(n\\pi{}x/L)$ ($n\\ge1$); 两端第二类给同样的 $\\lambda_n$ 但 $X_n=\\cos(n\\pi{}x/L)$ 且 $n$ 从 $0$ 起, $X_0=1$ 对应零特征值; 左一类右二类给 $\\lambda_n=\\frac{1}{L^2}((n-\\frac12)\\pi)^2$, $X_n=\\sin\\frac{(n-\\frac12)\\pi{}x}{L}$ ($n\\ge1$); 左二类右一类把正弦换成余弦.<br><br>后五种含第三类边界, 归结为超越方程: 左一类右三类是 $\\tan(\\mu{}L)=-\\frac{1}{\\sigma_2\\mu}$, 左三类右一类是 $\\tan(\\mu{}L)=-\\frac{1}{\\sigma_1\\mu}$; 左二类右三类 $\\cot(\\mu{}L)=\\frac{1}{\\sigma_2\\mu}$, 左三类右二类 $\\cot(\\mu{}L)=\\frac{1}{\\sigma_1\\mu}$; 两端三类 $\\cot(\\mu{}L)=\\frac{\\mu}{\\sigma_1+\\sigma_2}-\\frac{1}{\\mu}(\\frac{1}{\\sigma_1}+\\frac{1}{\\sigma_2})$.<br><br>无解析式的原因: 这些方程的解是 $\\tan$ 与直线的交点, 只能定位不能写出. 但用单调性可把根夹住: 第一组夹在 $((n-\\frac12)\\pi/L,(n+\\frac12)\\pi/L)$, 第二组夹在 $((n-1)\\pi/L,n\\pi/L)$; 每段一个根, 单调递增且 $\\lambda_n\\to\\infty$, 渐近地趋于纯一类或二类的结果.<br><br>性质四 (完备性) 证明从略, 但结论是方法能用的前提: 九种组合的 $\\{X_n\\}$ 都是 $L^2(0,L)$ 的完备正交基."),

("pde::3",
 "非齐次方程加齐次第一类边界怎么解? $T_n$ 的方程与解各是什么? 极限情形下这公式退化成什么?",
 "把 $u$ 与 $f,\\phi$ 都按 $\\{\\sin\\sqrt{\\lambda_n}x\\}$ 展开, 由完备性得 $T_n'+a^2\\lambda_nT_n=f_n(t)$, $T_n(0)=\\phi_n$, 其中 $f_n,\\phi_n$ 是相应的正弦系数.<br><br>$T_n(t)=\\phi_ne^{-a^2\\lambda_nt}+\\int_0^te^{-a^2\\lambda_n(t-\\tau)}f_n(\\tau)d\\tau$: 前一项是初值的衰减, 后一项是源的记忆积分 (Duhamel).<br><br>$f=0$ 时退化为纯衰减; $f$ 为常值时 $T_n\\to{}f_n/(a^2\\lambda_n)$, 达到稳态, 与 $\\Delta$ 的稳态解一致.<br><br>注意 $\\lambda_n$ 越大衰减越快, 故高频分量几乎立刻消失, 这也是解很快变光滑的原因."),

("pde::3",
 "一般齐次边值问题的三步法是什么? 每步用到的量怎么算?",
 "其一, 解空间特征值问题得 $\\lambda_n$ 与 $X_n$; 其二, 把 $f$ 与 $\\phi$ 关于 $\\{X_n\\}$ 展开: $f_n(t)=\\int_0^LfX_n/\\int_0^LX_n^2$, $\\phi_n$ 同理; 其三, 令 $u=\\sum{}T_nX_n$, $T_n=e^{-a^2\\lambda_nt}\\phi_n+\\int_0^te^{-a^2\\lambda_n(t-\\tau)}f_n(\\tau)d\\tau$.<br><br>三步的分工: 第一步定\"用哪组基\", 第二步算\"数据在基上的坐标\", 第三步逐个坐标解一阶 ODE.<br><br>适用条件: 边界必须是齐次的, 方程可以非齐次; 若边界非齐次, 必须先做 3.2.13 的齐次化, 否则 $u$ 不能直接按这组基展开 (展开式在边界上不为零).<br><br>这也是把\"无穷维\"问题降成\"可数无穷个一维问题\"的唯一通道."),

("pde::3",
 "非齐次边界怎么齐次化? 为什么 $w$ 最简取 $x$ 的线性函数? 什么时候不能取线性? 齐次化会带来什么副作用?",
 "取辅助函数 $w$ 使 $w(0,t)=g_1$, $w(L,t)=g_2$, 令 $u=v+w$: $v$ 满足齐次边界, 但方程变成 $v_t-a^2v_{xx}=f-w_t$, 初值变成 $\\phi-w(x,0)$.<br><br>最简 $w=\\frac{L-x}{L}g_1(t)+\\frac{x}{L}g_2(t)$: 线性函数在两个端点各取一个值, 且 $w_{xx}=0$, 不会给方程添二阶项, 只添 $w_t$ 这个已知源.<br><br>两端都是第二类时 $w$ 不能取线性: 线性的 $w_x$ 是常数, 无法同时满足两个不同的 $g$, 要用二次 $w=(g_2-g_1)\\frac{x^2}{2L}+g_1x$. 其余五类边界 (见 3.2.14) 都可取线性, 系数由端点条件解出.<br><br>副作用: 齐次化一般会把方程变成非齐次的, 所以齐次化必须放在最前面, 否则后面的展开公式不适用; 只有个别情形能让边界与方程同时齐次."),

("pde::3",
 "带低阶项的热方程怎么处理? $e^{-b^2t}$ 这个因子从哪来? 结果与直接投影有什么不同?",
 "$u_t-a^2u_{xx}+b^2u=0$ 加齐次边界与初值. 令 $u=e^{-b^2t}v$: 则 $u_t=-b^2u+e^{-b^2t}v_t$, $u_{xx}=e^{-b^2t}v_{xx}$, 代回得 $v_t-a^2v_{xx}=0$, 初值与边界都不变.<br><br>于是 $v$ 用标准分离变量, 再乘回因子: $u=\\sum_n\\phi_ne^{-(a^2\\lambda_n+b^2)t}\\sin(n\\pi{}x/L)$: 指数上多了一项 $b^2$, 衰减加快.<br><br>直接投影到 $X_n$ 上得到的是 $T_n'+(a^2\\lambda_n+b^2)T_n=0$, 结果完全相同. 两条路的差别只在\"先换元\"还是\"先投影\", 换元版更省事, 因为它避免了解带低阶项的一阶方程.<br><br>更一般的低阶项 $cu$ 也这样处理: 乘 $e^{ct}$ 消掉."),

("pde::3",
 "Schrödinger 方程怎么分离变量? 为什么 $\\Theta\\propto{}e^{-iEt/\\hbar}$ 是振荡而不是衰减? 点谱与连续谱各对应什么物理图像?",
 "$i\\hbar\\Psi_t=-\\frac{\\hbar^2}{2m}\\Psi_{xx}+V\\Psi$. 设 $\\Psi=\\psi(x)\\Theta(t)$, 除以 $\\Psi$ 得 $i\\hbar\\frac{\\Theta'}{\\Theta}=-\\frac{\\hbar^2}{2m}\\frac{\\psi''}{\\psi}+V(x)=E$: 左端只依赖 $t$, 右端只依赖 $x$, 故等于常数 $E$ (能量).<br><br>$\\Theta'/\\Theta=-iE/\\hbar$ 给 $\\Theta\\propto{}e^{-iEt/\\hbar}$: 指数是纯虚, 模长不变, 故是振荡; 热方程那边 $\\lambda>0$ 给实指数, 故是衰减. 差别全在方程里那个 $i$.<br><br>$\\psi$ 满足定态方程 $-\\frac{\\hbar^2}{2m}\\psi''+V\\psi=E\\psi$ 加边界条件: 这就是一个 Sturm–Liouville 型特征值问题, 特征值即能级.<br><br>展开 $\\Psi=\\sum_nc_ne^{-iE_nt/\\hbar}\\psi_n$, $c_n$ 是初始波函数在各能级的分量. $V$ 在无穷远增长足够快时只有点谱, 能级离散, 是束缚态; 否则出现连续谱 (散射态), 一般写成离散和加连续积分."),

("pde::3",
 "无限深势阱的能级与波函数是什么? 零点能为什么不可省? 能级间距为什么随 $n$ 变大而相对变小? 基态与激发态的节点数怎么数?",
 "阱内 $\\psi''+\\frac{2mE}{\\hbar^2}\\psi=0$, 由无限高势垒得 $\\psi(0)=\\psi(L)=0$, $E\\le0$ 无非零解. 于是 $E_n=\\frac{n^2\\hbar^2\\pi^2}{2mL^2}$, $\\psi_n=A_n\\sin(n\\pi{}x/L)$, 归一化后 $A_n=\\sqrt{2/L}$.<br><br>零点能: $E_1=\\frac{(\\hbar\\pi)^2}{2mL^2}\\ne0$, 经典粒子可以静止在阱底, 量子粒子不行; 这是测不准关系的直接后果.<br><br>$E_n\\asymp{}n^2$ 使能级分布不均, 但相邻间距 $\\Delta{}E_n\\approx\\frac{(\\hbar\\pi)^2}{mL^2}n$, 故 $n\\to\\infty$ 时 $\\Delta{}E_n\\ll{}E_n$: 高能级趋于连续, 对应经典极限.<br><br>节点: 基态除端点外无节点, 第 $k$ 个激发态有 $k$ 个节点. 时间演化的 $\\Psi=\\sum{}c_ne^{-iE_nt/\\hbar}\\sqrt{2/L}\\sin(n\\pi{}x/L)$ 是振荡的, 与热方程的扩散性截然不同."),

("pde::3",
 "圆域 Laplace 方程怎么分离变量? $\\Theta$ 的周期性为什么把 $\\mu$ 逼成整数? $R$ 的解为什么只留 $r^n$?",
 "极坐标下 $\\Delta{}u=\\frac1r(r u_r)_r+\\frac{1}{r^2}u_{\\theta\\theta}$. 设 $u=R\\Theta$ 得 $r^2\\frac{R''}{R}+r\\frac{R'}{R}=-\\frac{\\Theta''}{\\Theta}=\\lambda$: $\\Theta$ 满足 $\\Theta''+\\lambda\\Theta=0$ 且 $\\Theta(\\theta)=\\Theta(\\theta+2\\pi)$.<br><br>$\\lambda\\ge0$; $\\lambda=0$ 给 $\\Theta_0=1$; $\\lambda>0$ 时 $\\Theta=A\\cos\\mu\\theta+B\\sin\\mu\\theta$, $2\\pi$ 周期要求 $\\mu=1,2,\\cdots$ (若不是整数, 绕一圈值与导数都对不上). 故 $\\lambda_n=n^2$, $\\Theta_n=A_n\\cos{}n\\theta+B_n\\sin{}n\\theta$.<br><br>$R$ 满足 Cauchy–Euler 方程 $r^2R''+rR'-n^2R=0$, 通解 $R_0=C_0+D_0\\log{}r$, $R_n=C_nr^n+D_nr^{-n}$; 由原点有界去掉 $\\log{}r$ 与 $r^{-n}$, 只留 $r^n$.<br><br>故 $u=A_0+\\sum_{n\\ge1}(A_n\\cos{}n\\theta+B_n\\sin{}n\\theta)r^n$, 系数由 $f$ 的 Fourier 系数除以 $a^n$ 得; 再用 $\\frac12+\\sum\\rho^n\\cos{}n\\theta=\\frac12\\frac{1-\\rho^2}{1+\\rho^2-2\\rho\\cos\\theta}$ 合成圆内 Poisson 公式 $u=\\frac{1}{2\\pi}\\int\\frac{a^2-r^2}{a^2+r^2-2ar\\cos(\\theta-\\gamma)}f(\\gamma)d\\gamma$.<br><br>第二边值情形同法处理, 只是 $f$ 须满足相容条件 (平均为零)."),

("pde::3",
 "形式解为什么真的是古典解? 相容条件 $\phi(0)=\phi(L)$ 用在哪? $\\phi_n=O(1/n)$ 怎么得? 内部光滑性靠什么级数收敛?",
 "结论: $\\phi\\in{}C^1[0,L]$ 且 $\\phi(0)=\\phi(L)$ 时, $u=\\sum\\phi_ne^{-a^2\\lambda_nt}\\sin(n\\pi{}x/L)$ 属于 $C^\\infty([0,L]\\times(0,\\infty))\\cap{}C^0([0,L]\\times[0,\\infty))$ 且是古典解.<br><br>连续性: 分部积分时边界项带 $\\phi(\\zeta)\\cos\\frac{n\\pi\\zeta}{L}\\Big|_0^L$, 由 $\\phi(0)=\\phi(L)$ 且 $\\cos$ 在两端同值而抵消, 于是 $\\phi_n=\\frac{L}{n\\pi}a_n$, $a_n$ 是 $\\phi'$ 的 Fourier 系数; 由 Parseval 与 Cauchy 不等式得 $\\sum|\\phi_n|$ 收敛, 故级数一致收敛, $u\\in{}C^0$ 且边界为零, $t=0$ 时回到 $\\phi$.<br><br>内部光滑性: 逐项求导后 $|\\partial_x^m\\partial_t^ku_n|\\le(\\pi/L)^{m+2k}\\sup|\\phi_n|a^{2k}n^{m+2k}e^{-c n^2\\epsilon}$, 而 $\\sum{}n^{m+2k}e^{-cn^2\\epsilon}$ 收敛, 故在 $[0,L]\\times[\\epsilon,\\infty)$ 上内闭一致收敛, 任意阶可导.<br><br>要点: 边界条件给出 $\sin$ 在两端为零, 相容条件给出系数的 $1/n$ 衰减; 两者缺一, 一致收敛就断."),

("pde::3",
 "Fourier 级数怎么过渡到 Fourier 变换? $\\frac{1}{2\\pi}$ 的位置为什么各家不同? 变换的三个读法是什么?",
 "复形式 $f=\\sum_kc_ke^{ik\\pi{}x/L}$, $c_k=\\frac{1}{2L}\\int_{-L}^Lfe^{-ik\\pi{}z/L}dz$; 令 $\\xi_k=\\frac{k\\pi}{L}$, $\\Delta\\xi=\\frac\\pi{}L$, 则 $f=\\frac{1}{2\\pi}\\sum_k(\\int_{-L}^Lfe^{-i\\xi_kz}dz)e^{i\\xi_kx}\\Delta\\xi$; 令 $L\\to\\infty$ 时 $\\Delta\\xi\\to0$, 求和形式上变成积分: 内层是 $\\widehat{}f(\\xi)=\\int{}f(x)e^{-i\\xi{}x}dx$, 外层是逆变换 $\\frac{1}{2\\pi}\\int\\widehat{}f(\\xi)e^{i\\xi{}x}d\\xi$.<br><br>关键是 $\\frac{1}{2\\pi}$ 的来源: 它等于 $\\Delta\\xi$ 的极限除以 $2\\pi$, 所以只能出现在一处; 有些书把它劈成 $\\frac{1}{\\sqrt{2\\pi}}$ 两边各一半, 约定不同, 结果一致.<br><br>三个读法: 信号处理里 $x$ 是时间, $\\xi$ 是频率, 变换是频谱; 概率里逆变换 (不计因子) 是分布的特征函数; 物理里是同一波函数在位置与动量表象之间的切换.<br><br>可定义性: $f\\in{}L^1$ 就能定义正变换, $F\\in{}L^1$ 就能定义逆变换, 与可微性无关."),

("pde::3",
 "Fourier 积分定理说什么? 矩形函数的变换是什么? 为什么\"偶函数给实值, 间断给 $O(\\xi^{-1})$ 衰减\"?",
 "$f\\in{}L^1\\cap{}C^1$ 时 $f=\\mathcal{F}^{-1}\\mathcal{F}[f]$, 逆变换在主值意义下收敛: 先截断再取极限, 这是 $L^1$ 下唯一能保证的收敛方式.<br><br>矩形 $f_1=1$ 于 $|x|\\le{}A$ 给 $\\widehat{}f_1=\\frac{2\\sin\\xi{}A}{\\xi}$: 这是采样核的原型, 也是均匀分布的密度.<br><br>偶函数给实值: $\\widehat{}f=\\int{}f\\cos\\xi{}x-i\\int{}f\\sin\\xi{}x$, 奇部因对称抵消. 间断给 $O(\\xi^{-1})$: 分部积分时边界项不消失, 只能得 $1/\\xi$ 阶; 若 $f$ 连续而 $f'$ 间断, 再分部一次升到 $O(\\xi^{-2})$.<br><br>这条规律是后面判断\"解多光滑\"的标尺: 变换的衰减阶数等于原函数的可微阶数加一."),

("pde::3",
 "Fourier 变换有哪些运算性质? 微分与乘法为什么互为对偶? 卷积定理怎么用? n 维与乘积函数怎么处理?",
 "线性; 伸缩 $\\mathcal{F}[f(cx)]=\\frac{1}{|c|}\\widehat{}f(\\xi/c)$; 平移 $\\mathcal{F}[f(x-a)]=e^{-i\\xi{}a}\\widehat{}f$, 反向 $\\mathcal{F}[fe^{iax}]=\\widehat{}f(\\xi-a)$.<br><br>微分: $\\mathcal{F}[f']=i\\xi\\widehat{}f$ (分部积分, 边界项由 $f\\in{}L^1$ 消失), 高阶 $(i\\xi)^n\\widehat{}f$. 积分: $\\mathcal{F}[\\int_{-\\infty}^xf]=\\frac{1}{i\\xi}\\widehat{}f$.<br><br>乘法: $\\mathcal{F}[xf]=i\\frac{d}{d\\xi}\\widehat{}f$: 与微分恰好互换角色——$x$ 乘变成 $\\xi$ 求导, $x$ 求导变成 $\\xi$ 乘. 这条对偶是常数变易法与算子演算的基础.<br><br>卷积: $(f*g)(x)=\\int{}f(x-y)g(y)dy$ 满足 $\\mathcal{F}[f*g]=\\widehat{}f\\widehat{}g$: 时域卷积等于频域乘积, 于是把卷积方程解成乘积; 反向 $\\mathcal{F}[fg]=\\frac{1}{2\\pi}\\widehat{}f*\\widehat{}g$.<br><br>Parseval: $\\int|f|^2=\\frac{1}{2\\pi}\\int|\\widehat{}f|^2$, 能量在两种表示下守恒.<br><br>$n$ 维: $\\widehat{}f=\\int_{\\mathbb{R}^n}fe^{-i\\langle\\xi,x\\rangle}dx$, $\\langle\\xi,x\\rangle=\\sum\\xi_ix_i$; 乘积函数 $f=\\prod{}f_i(x_i)$ 给 $\\widehat{}f=\\prod\\widehat{}f_i(\\xi_i)$, 故高维热核就是各方向一维核的乘积."),

("pde::3",
 "$e^{-x}$, $e^{-|x|}$, $e^{-t|\\xi|}$, $e^{-x^2/2}$ 的变换各是什么? 光滑度与衰减阶怎么对应? Gauss 那个变换为什么必须走复围道?",
 "$e^{-x}$ ($x>0$): $\\frac{1}{1+i\\xi}$; 非偶故复值, 间断故 $O(\\xi^{-1})$.<br><br>$e^{-|x|}$: $\\frac{2}{1+\\xi^2}$; 偶故实值, 连续但导数在 0 间断, 故 $O(\\xi^{-2})$: 光滑度每升一级, 衰减多一阶.<br><br>$\\mathcal{F}^{-1}[e^{-t|\\xi|}]=\\frac{t}{\\pi(t^2+x^2)}$ ($t>0$): 由 $\\mathcal{F}[e^{-a|x|}]=\\frac{2a}{a^2+\\xi^2}$ 与 $\\mathcal{F}^{-1}[F]=\\frac{1}{2\\pi}\\widehat{}F(-\\xi)$ 合成; 这个核就是半平面与半空间 Poisson 核的一维原型.<br><br>$\\mathcal{F}[e^{-x^2/2}]=\\sqrt{2\\pi}e^{-\\xi^2/2}$: Gauss 是变换的特征函数, 变到自身. 证明要配成 $e^{-(x+i\\xi)^2/2}$ 后沿矩形围道积分: $e^{-z^2/2}$ 整函数, 回路上积分为零, 两端竖边的积分随 $R\\to\\infty$ 消失, 于是横边积分相等, 剩下的就是 $\\int{}e^{-x^2/2}=\\sqrt{2\\pi}$.<br><br>一般式: $\\mathcal{F}[e^{-Ax^2}]=\\sqrt{\\pi/A}e^{-\\xi^2/4A}$, 高维 $\\mathcal{F}[e^{-A|x|^2}]=(\\pi/A)^{n/2}e^{-|\\xi|^2/4A}$; 这个公式正是热核的来历."),

("pde::3",
 "热传导方程初值问题怎么用 Fourier 变换解? 频域方程为什么变成一阶 ODE? 热核是什么?",
 "对 $x$ 作变换, $\\widehat{}u(\\xi,t)$ 满足 $\\frac{d\\widehat{}u}{dt}+a^2\\xi^2\\widehat{}u=\\widehat{}f$, $\\widehat{}u(\\xi,0)=\\widehat\\phi$: 空间导数变成 $\\xi$ 的乘法, 偏微分方程降成每个 $\\xi$ 一个一阶线性 ODE.<br><br>解: $\\widehat{}u=\\widehat\\phi{}e^{-a^2\\xi^2t}+\\int_0^t\\widehat{}f(\\xi,\\tau)e^{-a^2\\xi^2(t-\\tau)}d\\tau$: 前项是初值, 后项是源的记忆.<br><br>逆变换: 由 $\\mathcal{F}[e^{-Ax^2}]=\\sqrt{\\pi/A}e^{-\\xi^2/4A}$ 反解得 $\\mathcal{F}^{-1}[e^{-a^2\\xi^2t}]=\\frac{1}{2a\\sqrt{\\pi{}t}}e^{-x^2/4a^2t}=K(x,t)$, 这就是热核 (基本解).<br><br>于是 $u=K*\\phi+\\int_0^tK(\\cdot,t-\\tau)*f(\\cdot,\\tau)d\\tau$, 即 Poisson 积分.<br><br>$K$ 的读法: $K(\\cdot,t)$ 是单位热源在 $t$ 时刻的温度分布, 一个宽 $\\sqrt{t}$ 的 Gauss 包; 把初值按这个包加权平均, 就得到时刻 $t$ 的温度."),

("pde::3",
 "高维初值问题的解怎么写? 高维核为什么是一维核的 $n$ 重积?",
 "$K(x,t)=(\\frac{1}{2a\\sqrt{\\pi{}t}})^nexp(-\\frac{|x|^2}{4a^2t})H(t)$, 解为 $u=\\int_{\\mathbb{R}^n}K(x-z,t)\\phi(z)dz+\\int_0^t\\int_{\\mathbb{R}^n}K(x-z,t-\\tau)f(z,\\tau)dzd\\tau$.<br><br>核是乘积形式的原因: $e^{-|x|^2/4a^2t}=\\prod_ie^{-x_i^2/4a^2t}$, 而 $\\mathcal{F}$ 对乘积函数逐分量作用, 故高维变换等于 $n$ 个一维变换的乘积, 逆变换同理.<br><br>含义: 各方向的热传导互不干扰, 高维核就是 $n$ 个独立一维 Gauss 包的张量积; 归一化因子因此也是 $n$ 次幂.<br><br>这也解释了为何 $\\sup|u|\\le\\sup|\\phi|$ 在任意维都成立: 核的总积分为 1."),

("pde::3",
 "Poisson 积分给出的 $u$ 怎么验证? 光滑性靠什么控制? 初始条件怎么用远近分解证? $\\phi$ 的界能放松到什么程度?",
 "$\\phi\\in{}C\\cap{}L^\\infty$ 且 $f=0$ 时, $u\\in{}C^\\infty(\\mathbb{R}\\times\\mathbb{R}^+)\\cap{}C^0(\\mathbb{R}\\times[0,\\infty))$ 且是解.<br><br>有界: $|u|\\le\\sup|\\phi|\\int{}e^{-y^2}dy=\\sup|\\phi|$ (换元 $y=(x-z)/(2a\\sqrt{t})$), 核积分为 1.<br><br>光滑: 对 $\\partial_x^m\\partial_t^kK$ 用 $t^{-1/2}K(|x-z|,t)P_{mk}(|x-z|,t^{-1/2})$ 型的界, 在 $[-R,R]\\times[\\delta,T]$ 上被积函数被 $C/|z|^2$ 控制, 故积分一致收敛, 可任意次逐项求导; 而 $K$ 本身满足齐次方程, 故 $u$ 也满足.<br><br>初值: 换元得 $u=\\frac{1}{\\sqrt\\pi}\\int\\phi(x+2a\\sqrt{t}y)e^{-y^2}dy$, 于是 $u-\\phi(x_0)$ 拆成两块: $|y|>N$ 的尾部由 $e^{-y^2}$ 可积压到 $\\epsilon/2$; $|y|\\le{}N$ 由 $\\phi$ 在 $x_0$ 的连续性压到 $\\epsilon/2$ (需 $|x-x_0|<\\delta$, $t<\\delta$).<br><br>放松: $|\\phi|\\le{}Me^{Ax^2}$ 时同一积分在 $0\\le{}t<\\frac{1}{4a^2A}$ 内仍是解; 越过这个时刻 Gauss 包压不住指数增长, 解可能爆破, 这与 Tikhonov 反例是同一现象的两面.<br><br>另外三条性质: 奇偶, 周期性会传给解; 解有无限传播速度——初值支在 $[x_0-\\delta,x_0+\\delta]$ 且非负时, $t>0$ 时刻任意 $x$ 处 $u>0$, 因为核处处为正. 这与波动方程的有限传播速度正相反."),

("pde::3",
 "半平面 Laplace 方程的 Dirichlet 问题怎么用 Fourier 变换解? 有界性条件在哪一步砍掉一半解? 结果与第二章什么公式重合?",
 "$u_{xx}+u_{yy}=0$ ($y>0$), $u(x,0)=\\phi$. 对 $x$ 变换得 $\\frac{d^2\\widehat{}u}{dy^2}-\\xi^2\\widehat{}u=0$; 通解 $Ae^{\\xi{}y}+Be^{-\\xi{}y}$ ($\\xi\\ne0$), 线性于 $y$ ($\\xi=0$).<br><br>由 $y\\to\\infty$ 有界: $\\xi>0$ 时 $e^{\\xi{}y}$ 爆炸故 $A=0$, $\\xi<0$ 时 $e^{-\\xi{}y}$ 爆炸故 $B=0$, $\\xi=0$ 时线性项必须为零. 合起来 $\\widehat{}u=C(\\xi)e^{-y|\\xi|}$, 即用 $|\\xi|$ 把两半统一.<br><br>由边界值 $C=\\widehat\\phi$, 而 $\\mathcal{F}^{-1}[e^{-y|\\xi|}]=\\frac{y}{\\pi(y^2+x^2)}$, 故 $u=\\frac1\\pi\\int\\frac{y\\phi(z)}{y^2+(x-z)^2}dz$.<br><br>这正是第 2.7 节半空间 Poisson 积分在 $n=2$ 的形式; 两条路 (Green 函数与 Fourier 变换) 在对称区域必重合, 这也说明 $e^{-y|\\xi|}$ 的逆变换就是二维 Poisson 核."),

("pde::3",
 "半空间热方程的第一边值问题怎么用延拓处理? 为什么出现 $K(x-z)-K(x+z)$? 第二边值该用哪种延拓?",
 "$u_t-a^2u_{xx}=0$ 于 $x>0$, $u(x,0)=\\phi$ ($x\\ge0$), $u(0,t)=0$: 把 $\\phi$ 奇延拓到全轴 $\\widetilde\\phi(x)=\\phi(x)$ ($x>0$), $-\\phi(-x)$ ($x<0$), 则全轴初值问题的解限制到 $x>0$ 就是所求.<br><br>展开: $u=\\int_0^\\infty[K(x-z,t)-K(x+z,t)]\\phi(z)dz$. 减号来自奇延拓: 镜像点 $-z$ 的贡献带负号, 使 $x=0$ 处两项相等而抵消, 正好满足 $u(0,t)=0$.<br><br>第二边值 $u_x(0,t)=0$ 用偶延拓: 镜像贡献相加, $K(x-z)+K(x+z)$, 在 $x=0$ 处两项的 $x$ 导数符号相反故和为零.<br><br>读法: 延拓就是在镜像处放一个符号相配的虚拟源, 与第二章镜像法同构; 边界条件决定符号, Dirichlet 取反, Neumann 取同."),

("pde::3",
 "热方程初边值问题的弱极值原理怎么证? 为什么取 $v=u-\\epsilon{}t$? 内点最大值为什么矛盾? $T<\\infty$ 起什么作用?",
 "$u_t-a^2\\Delta{}u\\le0$ 时 $\\max_{\\overline{Q_T}}u=\\max_{\\partial_pQ_T}u$ (反向给最小).<br><br>只证上界. 若 $u$ 在内点 $(x_0,t_0)\\notin\\partial_pQ_T$ 取最大, 则 $\\Delta{}u\\le0$, $u_t\\ge0$, 于是 $u_t-a^2\\Delta{}u\\ge0$, 与 $\\le0$ 不矛盾——两种符号可能同时为零. 取 $v=u-\\epsilon{}t$ 把不等式加强成严格: $v_t-a^2\\Delta{}v=u_t-a^2\\Delta{}u-\\epsilon<0$; 此时内点最大仍给 $v_t\\ge0$, $\\Delta{}v\\le0$, 即 $v_t-a^2\\Delta{}v\\ge0$, 严格矛盾. 故 $v$ 的最大值在抛物边界.<br><br>再取极限: $\\max u\\le\\max(u-\\epsilon{}t)+\\epsilon{}T\\le\\max_{\\partial_p} u+\\epsilon{}T$, 由 $T<\\infty$ 令 $\\epsilon\\to0$ 即得. 若 $T=\\infty$, 最后这步失效——这正是为什么全空间问题要另作截断.<br><br>要点: 时间方向只有一个, 内点极大不可能同时满足 $u_t\\ge0$ 与 $-a^2\\Delta{}u\\le0$ 的严格要求, 这个不对称就是抛物型比椭圆型更强的来源."),

("pde::3",
 "热方程的 Dirichlet 最大模估计是什么? 辅助函数 $w_\\pm=Ft+\\Phi\\pm{}u$ 怎么用? 与椭圆情形相比右端多了什么?",
 "$\\max_{\\overline{Q_T}}|u|\\le{}T\\max|f|+\\max_{\\partial_pQ_T}|\\phi|$.<br><br>令 $w_\\pm=Ft+\\Phi\\pm{}u$: 则 $(w_\\pm)_t-a^2\\Delta{}w_\\pm=F\\pm{}f\\ge0$, 抛物边界上 $w_\\pm=Ft+\\Phi\\pm\\phi\\ge0$; 由弱极值原理的最小值版, $\\min_{\\overline{Q_T}}w_\\pm\\ge0$, 即 $\\mp{}u\\le{}Ft+\\Phi$, 合并得 $|u|\\le{}Ft+\\Phi\\le{}FT+\\Phi$.<br><br>与椭圆的差别: 椭圆那边系数是 $d^2/2n$, 与区域尺寸的平方同量; 抛物这边是 $T$, 与时间长度同量. 原因是热方程的时间一阶项允许源项\"累积\", 源在 $(0,T)$ 上的总量按 $T$ 计.<br><br>$T$ 也解释了为何长时间后估计不紧: 源项的影响线性增长, 而解本身可能有界."),

("pde::3",
 "热方程解的唯一性与稳定性怎么得到? 为什么说它们只是最大模估计的推论?",
 "唯一: 两解之差 $w$ 满足齐次方程, 抛物边界为零; 由最大模估计 $\\max|w|\\le0$, 故 $w=0$. 或直接用弱极值原理, 不必经过估计.<br><br>稳定: 两解之差满足同一估计, $\\max|u_1-u_2|\\le{}T\\max|f_1-f_2|+\\max|\\phi_1-\\phi_2|$, 故数据在最大模意义下小, 解就差得小; 对任意 $\\epsilon$ 取 $\\delta=\\epsilon/\\max\\{1,T\\}$ 即可.<br><br>要点的分工: 极值原理管\"比较\", 估计把比较写成定量不等式; 唯一性是估计取数据为零的特例, 稳定性是估计取两解之差的特例.<br><br>注意稳定性的模是最大模, 与能量估计给的 $L^2$ 模不同 (见 3.4.9)."),

("pde::3",
 "全空间初值问题的最大模估计怎么证? 为什么要在 $B_R$ 里造截断函数 $\\frac{M}{R^2}(|x|^2+2na^2t)$? 增长条件能放松到什么程度?",
 "$f\\in{}L^\\infty$, $\\phi\\in{}L^\\infty$, $u$ 有界时 $\\sup|u|\\le{}T\\sup|f|+\\sup|\\phi|$.<br><br>难点: 全空间没有边界, 弱极值原理的\"最小值在抛物边界取到\"不成立. 办法是在 $Q_T^R=B_R\\times(0,T]$ 上造 $w=Ft+\\Phi+\\frac{M}{R^2}(|x|^2+2na^2t)\\pm{}u$, $M=\\sup|u|$: 空间项的系数选 $2na^2$ 是为了让 $\\Delta(|x|^2+2na^2t)=2n-2n=0$, 于是 $w_t-a^2\\Delta{}w=F\\pm{}f\\ge0$, 而侧边界上 $\\frac{M}{R^2}R^2=M$ 恰好压住 $\\pm{}u$; 初值面上 $\\Phi+\\frac{M|x|^2}{R^2}\\ge0$.<br><br>由弱极值原理得 $|u|\\le{}Ft+\\Phi+\\frac{M}{R^2}(|x|^2+2na^2t)$; 固定 $(x,t)$ 取 $R\\to\\infty$ 即得.<br><br>那个二次项的作用: 它自己调和, 又在半径 $R$ 处给出恰好等于 $M$ 的边界值, 于是把\"无界区域\"换成\"有界区域\"而不改变方程, 最后让 $R$ 跑掉.<br><br>放松: $|\\phi|\\le{}Me^{A|x|^2}$ 时解满足 $|u|\\le{}M(1-4Aa^2t)^{-n/2}exp(\\frac{A|x|^2}{1-4Aa^2t})$, 只用 $0\\le{}t<\\frac{1}{4Aa^2}$; 这与 Tikhonov 反例的临界时刻一致."),

("pde::3",
 "能量估计怎么推? 为什么乘 $u$ 后积分? 为什么 $E'=E+f^2$ 要用积分因子 $e^{-t}$? 得到的界为什么对长时间不紧?",
 "以 $u$ 乘方程并在 $\\Omega$ 上积分, 用散度定理与 $u|_{\\partial\\Omega}=0$: $\\int{}uf=\\frac12\\frac{d}{dt}\\int{}u^2+a^2\\int|\\nabla{}u|^2$: 边界项消失, 剩下能量与耗散.<br><br>用 Cauchy 不等式 $2\\int{}uf\\le\\int{}u^2+\\int{}f^2$ 得 $E'(t)\\le{}E(t)+\\int{}f^2$, 其中 $E(t)=\\int{}u^2+2a^2\\int_0^t\\int|\\nabla{}u|^2$: 这是一个 Gronwall 型不等式.<br><br>乘 $e^{-t}$ 化为 $(e^{-t}E)'\\le{}e^{-t}\\int{}f^2$, 从 0 积分到 $t$ 得 $\\int{}u^2\\le{}e^t(\\int\\phi^2+\\int_0^t\\int{}e^{-\\tau}f^2)$.<br><br>为什么对长时间不紧: 右端带 $e^t$, 平直地说数据不变时上界指数增长, 而实际解早该趋于稳态. 这个缺陷由极值原理的最大模估计补上, 那里右端是 $T\\sup|f|+\\sup|\\phi|$, 随时间只线性增长.<br><br>两类稳定性的分工: 能量给 $L^2$ 范数下的稳定, 极值原理给最大模范数下的稳定; 前者适合弱解与变分, 后者适合古典解与比较."),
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
