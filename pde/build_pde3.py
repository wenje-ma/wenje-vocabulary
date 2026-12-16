# -*- coding: utf-8 -*-
"""重建 第三批: 第 2 章 2.1-2.5. 默认 dry-run, NEW-PDE3 才落库."""
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "NEW-PDE3"))

CARDS = [
("pde::2",
 "Poisson 方程与调和函数怎么定义? 符号约定里有哪两处容易踩坑? $\\alpha_n$ 与 $\\omega_n$ 什么关系?",
 "开集上 $\\Delta{}u=\\sum{}D_i^2u=f$ 称 Poisson 方程, $f\\equiv0$ 时称 Laplace 方程; $u\\in{}C^2$ 且 $\\Delta{}u=0$ 称经典调和函数.<br><br>第一处约定: 有的教材把 $-\\Delta{}u=f$ 叫 Poisson 方程, 差一个符号, 基本解与 Green 公式要跟着改. 本章一律用 $\\Delta{}u=f$, 基本解取满足 $-\\Delta\\Gamma=\\delta_0$ 且在原点 $\\Gamma\\to+\\infty$ 的那个.<br><br>第二处是量: $\\alpha_n=|B_1|$ 是单位球体积, $\\omega_n=|\\partial{}B_1|$ 是单位球面面积, $\\omega_n=n\\alpha_n$; 平均积分写成 $\\fint_Eu$. 这套记号在平均值性质与 Harnack 常数里反复要用, 记错就全盘错."),

("pde::2",
 "稳态热传导怎么从 Fourier 定律走到 $\\Delta{}u=f$? 三类边界条件各对应什么物理约束? 稳态为什么不是热流为零?",
 "Fourier 定律 $\\boldsymbol{q}=-k\\nabla{}u$ ($k>0$), 局部能量守恒 $c\\rho\\partial_tu+\\nabla\\cdot\\boldsymbol{q}=Q$, 消去 $\\boldsymbol{q}$ 得 $c\\rho\\partial_tu-k\\Delta{}u=Q$. 稳态 $\\partial_tu=0$ 时 $\\Delta{}u=-Q/k$, 把 $-Q/k$ 记作 $f$ 即 $\\Delta{}u=f$; 无内热源 $f=0$.<br><br>三类边界: Dirichlet $u=g$ 给定边界温度; Neumann $D_\\nu{}u=g$ 给定外法向导数, 即给定热通量 $-kD_\\nu{}u$, 绝热即 $g=0$; Robin $D_\\nu{}u+au=g$ 描述与外界换热, $a$ 是换热强度.<br><br>稳态只要求任一区域的净流入与内热源平衡, 不要求处处无热流. 无热源时这条守恒在数学上的两个化身就是平均值性质与极值原理."),

("pde::2",
 "静电场为什么归结为 Poisson 方程? 解析函数的实部虚部为什么调和? 为什么共形映射与调和共轭只在二维有效?",
 "$\\nabla\\cdot\\boldsymbol{E}=\\rho/\\epsilon_0$ 与 $\\boldsymbol{E}=-\\nabla\\phi$ 给出 $\\Delta\\phi=-\\rho/\\epsilon_0$: 无电荷处电势调和, 点电荷除该点外调和, 该点的奇性正是基本解的物理原型; 接地导体 $\\phi=0$ 与镜像法就是用区域外的虚拟电荷造 Green 函数.<br><br>解析 $F=u+iv$ 满足 $u_x=v_y$, $u_y=-v_x$, 于是 $\\Delta{}u=u_{xx}+u_{yy}=v_{yx}-v_{xy}=0$, 同理 $\\Delta{}v=0$; 单连通平面区域内每个实调和函数都有调和共轭, 故可看成某解析函数的实部. $z^2$ 给 $x^2-y^2$ 与 $2xy$; $\\log{}z$ 给 $\\log|z|$ 与 $\\arg{}z$, 后者在穿孔平面上不能取单值连续分支.<br><br>共形映射与调和共轭依赖复结构, 高维没有对应物; 基本解也现出维数差异: 二维是对数, 高维是负幂 $|x|^{2-n}$."),

("pde::2",
 "经典 Dirichlet 问题怎么叙述? 研究边值问题分哪三个层次? 一般椭圆算子为什么不能照搬平均值那一套?",
 "$\\Delta{}u=f$ 于 $\\Omega$, $u=g$ 于 $\\partial\\Omega$, 解取 $C^2(\\Omega)\\cap{}C(\\overline\\Omega)$ 类, 这就是经典 Dirichlet 问题.<br><br>三个层次: 一是唯一性与稳定性, 有解时解是否唯一, 是否连续依赖数据; 二是特殊区域的存在性, 半空间, 球等对称区域能否写出公式; 三是一般区域的存在性, 没有显式公式时能否仍证明解存在. 本章依次用弱极值原理, Green 函数与镜像法, Perron 方法解决这三层.<br><br>一般椭圆算子 $Lu=a_{ij}D_{ij}u+b_iD_iu+cu$ 通常没有球面平均值公式, 也难有显式基本解; 但比较原理, 先验估计与由常系数模型过渡到一般算子的方法仍适用, 这是本章后续标准做法的理由."),

("pde::2",
 "球面平均的导数公式是什么? 证明为什么先作代换 $y=x+r\\theta$? 为什么 $r<R$ 就够了?",
 "记 $A(r)$ 为 $\\partial{}B_r(x)$ 上的平均, 则 $A'(r)=\\frac{1}{\\omega_nr^{n-1}}\\int_{B_r(x)}\\Delta{}u=\\fint_{\\partial{}B_r(x)}D_\\nu{}u$: 球面平均的增长率等于内部 $\\Delta{}u$ 的总量.<br><br>代换 $y=x+r\\theta$ 把区域固定成 $|\\theta|=1$, 使 $dS_y=r^{n-1}dS_\\theta$, 于是对 $r$ 的导数变成对被积函数的内积 $\\nabla{}u\\cdot\\theta=D_\\nu{}u$, 可以合法进积分号.<br><br>再用散度定理把球面上的法向导数积分换成球内 $\\Delta{}u$ 的积分. 这一步只在 $r<R$ 时用, 故不必假设 $u$ 在 $\\overline{B_R}$ 上 $C^1$; 若只在开球内光滑, 先在小的 $r$ 上算再令 $r\\to{}R^-$."),

("pde::2",
 "调和函数的平均值性质是什么? 球体平均怎么从球面平均推出来? 逆命题靠哪两件事成立?",
 "$u$ 调和时对每个 $B_r(x)\\subset\\Omega$ 有 $u(x)=\\fint_{\\partial{}B_r}u=\\fint_{B_r}u$: 中心值等于任意邻域平均.<br><br>球面版由 $A'(r)=0$ 得 $A$ 为常数, 再由连续性 $\\lim_{r\\to0}A(r)=u(x)$. 球体版是把球面版乘以 $\\omega_ns^{n-1}$ 从 $0$ 到 $r$ 积分, 左端 $\\int_0^r\\omega_ns^{n-1}u(x)ds=\\alpha_nr^nu(x)$, 右端是 $B_r$ 上的积分, 除体积即得.<br><br>逆命题: 若 $u\\in{}C^2$ 且充分小的球面平均都等于 $u(x)$, 则 $A'(r)=0$, 由引理 2.2.1 得 $\\int_{B_r}\\Delta{}u=0$ 对一切小 $r$ 成立, 除以体积令 $r\\to0$, 靠 $\\Delta{}u$ 连续得 $\\Delta{}u(x)=0$. 两件事缺一不可: 积分恒为零, 加上 $\\Delta{}u$ 连续.<br><br>意义: 函数不能在一点附近始终偏大, 把这条用于最大值点即强极值原理."),

("pde::2",
 "下调和函数怎么定义? 为什么叫\"下\"? 次平均值性质的三段不等式怎么来的?",
 "$\\Delta{}u\\ge0$ 称下调和, $\\Delta{}u\\le0$ 称上调和. 一维读法: 凸函数 $u''\\ge0$ 是下调和, 且 $u(x)$ 不超过对称小区间两端值的平均, 故\"下\"指函数值偏低, 图像向上弯.<br><br>次平均: $u(x)\\le\\fint_{B_r}u\\le\\fint_{\\partial{}B_r}u$ (反过来是上调和的方向). 由 $\\Delta{}u\\ge0$ 得 $A'(s)\\ge0$, 故 $0<s<r$ 时 $u(x)=\\lim_{s\\to0}A(s)\\le{}A(s)\\le{}A(r)$.<br><br>再以权重 $\\omega_ns^{n-1}$ 在 $(0,r)$ 上积分, 三项分别除以 $\\alpha_nr^n$ 就是 $u(x)$, 球体平均, 球面平均. 上调和的情形对 $-u$ 用同一结论.<br><br>例: $|x|^2$ 满足 $\\Delta=2n$ 是下调和, $-|x|^2$ 上调和, $x_1^2-x_2^2$ 调和, 因为它同时满足两个方向的等式."),

("pde::2",
 "平均值性质的逆定理结论是什么? 证明为什么取径向磨光核? 为什么只假设连续就能得到 $C^\\infty$?",
 "设 $u\\in{}C(\\Omega)$ 且每点充分小球面平均等于该点值, 则 $u\\in{}C^\\infty(\\Omega)$ 且调和.<br><br>取径向核 $\\eta(x)=\\tilde\\eta(|x|)$, 令 $\\eta_\\epsilon=\\epsilon^{-n}\\eta(x/\\epsilon)$, $u_\\epsilon=\\eta_\\epsilon*u$. 径向是关键: 球坐标下每一层球面 $\\partial{}B_r(x)$ 上的 $u$ 都能整块换成平均值, 于是 $u_\\epsilon(x)=\\int_0^\\epsilon\\epsilon^{-n}\\tilde\\eta(r/\\epsilon)\\omega_nr^{n-1}u(x)dr=u(x)\\int\\eta_\\epsilon=u(x)$.<br><br>故 $u$ 在 $\\Omega_\\epsilon$ 上等于光滑函数 $u_\\epsilon$, $\\epsilon$ 任意即 $u\\in{}C^\\infty$, 再回落到定理 2.2.3 的逆命题得 $\\Delta{}u=0$. 结论的意义: 连续性加局部平均值已足够, 不必先假设可微——平均值性质本身是正则性的来源.<br><br>推论: 调和函数列若在每个紧子集上一致收敛, 极限仍调和, 因为平均值等式可以过极限."),

("pde::2",
 "弱极值原理三条各说什么? 证明中为什么要加 $\\epsilon|x|^2$? 内点最大值处推出什么矛盾?",
 "有界区域, $u\\in{}C^2\\cap{}C(\\overline\\Omega)$: $\\Delta{}u\\ge0$ 时 $\\max_{\\overline\\Omega}u=\\max_{\\partial\\Omega}u$; $\\Delta{}u\\le0$ 时 $\\min$ 同理; $\\Delta{}u=0$ 时 $\\min_{\\partial\\Omega}u\\le{}u(x)\\le\\max_{\\partial\\Omega}u$.<br><br>单有 $\\Delta{}u\\ge0$ 时, 内点最大值只能推出 $\\Delta{}u\\le0$, 与 $\\Delta{}u\\ge0$ 可能同时为零, 卡不住. 加 $\\epsilon|x|^2$ 把符号加强成严格: $\\Delta{}u_\\epsilon\\ge2n\\epsilon>0$.<br><br>若 $u_\\epsilon$ 在内点取最大, 则 $\\nabla{}u_\\epsilon=0$ 且 $D^2u_\\epsilon$ 半负定, 迹 $\\Delta{}u_\\epsilon\\le0$, 与严格正矛盾. 故最大值在边界, $\\max_{\\overline\\Omega}u\\le\\max_{\\partial\\Omega}u+\\epsilon{}R^2$, 令 $\\epsilon\\to0$ 即得.<br><br>这个方法只用内点极值处一二阶导数的符号与辅助函数, 不依赖球面平均, 换成满足适当符号条件的一般椭圆算子仍可照做, 故更适合推广; 强极值原理走平均值那一路, 便于推广到 $C^0$ 下调和与 Perron 方法."),

("pde::2",
 "Dirichlet 问题的唯一性怎么证? 为什么必须假设 $\\Omega$ 有界? 外部区域为什么不能直接照搬?",
 "设 $u_1,u_2$ 两个解, $w=u_1-u_2$ 满足 $\\Delta{}w=0$ 且 $w|_{\\partial\\Omega}=0$; 由弱极值原理 $0\\le{}w\\le0$, 故 $w\\equiv0$.<br><br>唯一性只用到弱极值原理, 不需要显式解. 有界性保证最大值在闭包上取到, 否则边界值未必控制住内部.<br><br>外部区域里解在无穷远处还有一个自由度, 必须额外控制 $u$ 在无穷远的行为, 且所需条件随维数而变 (第 2.8 节专门处理), 不能直接搬这条定理."),

("pde::2",
 "最大模估计的内容与证明思路是什么? 辅助函数为什么带 $d^2-|x-\\hat{x}|^2$? 常数为什么不必最优?",
 "有界区域, $d=\\operatorname{diam}\\Omega$, $\\Delta{}u=f$, $u=g$, 则 $\\sup_\\Omega|u|\\le\\sup_{\\partial\\Omega}|g|+\\frac{d^2}{2n}\\sup_\\Omega|f|$: 边界数据与源项分开控制, 系数只依赖直径与维数.<br><br>记 $\\Phi=\\sup|g|$, $F=\\sup|f|$, 造 $w=\\Phi+\\frac{F}{2n}(d^2-|x-\\hat{x}|^2)-u$. 用 $\\Delta|x-\\hat{x}|^2=2n$ 把源项消掉: $\\Delta{}w=-F-f\\le0$, 故 $w$ 上调和; 取 $\\hat{x}\\in\\Omega$ 并由直径定义保证 $d^2-|x-\\hat{x}|^2\\ge0$, 于是边界上 $w\\ge\\Phi-g\\ge0$, 由弱最小值原理 $w\\ge0$, 得 $u\\le\\Phi+\\frac{Fd^2}{2n}$; 对 $-u$ 重复即得.<br><br>这个二次比较函数把非齐次方程改成上调和方程的做法, 后面可去奇点, Hopf 引理, 一般椭圆方程的先验估计都用. 常数只需一个能用的, 不追求最优.<br><br>推论: 两解之差满足同样的估计, 故解连续依赖数据; $f_k,g_k$ 一致收敛则解一致收敛."),

("pde::2",
 "内部一阶导数估计是什么? 证明中为什么要先对 $D_iu$ 用平均值再用散度定理? 常数随 $R$ 怎么变?",
 "$u$ 在 $\\Omega$ 调和, $B_R(x)\\subset\\Omega$, 则 $|D_iu(x)|\\le\\frac{n}{R}\\max_{B_R}|u|$: 内部导数被同球上的函数值控制, 半径越小界越松.<br><br>由逆定理 $u$ 光滑, 故 $D_iu$ 也调和, 可对它用球体平均值: $D_iu(x)=\\frac{1}{\\alpha_nR^n}\\int_{B_R}D_iu$. 再用散度定理把体积分换成 $\\int_{\\partial{}B_R}u\\nu_i$, 把中心处的导数换成球面上原函数的积分, 这一步是关键: 导数不可控, 函数值可控.<br><br>由 $|\\nu_i|\\le1$ 与 $\\omega_n=n\\alpha_n$ 得 $|D_iu|\\le\\frac{\\omega_nR^{n-1}}{\\alpha_nR^n}\\max|u|=\\frac{n}{R}\\max|u|$.<br><br>常数不必最优, $R$ 变小时右端按 $R^{-1}$ 增长; 这条估计是 Liouville 与梯度估计的共同起点."),

("pde::2",
 "有界调和函数的 Liouville 定理怎么证? 为什么全空间上会逼出常数? 哪些例子说明界不能去掉?",
 "$u$ 在 $\\mathbb{R}^n$ 调和且 $|u|\\le{}M$, 则 $u$ 为常数. 证: 固定 $x$ 与 $i$, 对任意 $R>0$ 用 $|D_iu(x)|\\le{}nM/R$, 令 $R\\to\\infty$ 得 $D_iu(x)=0$, 由 $x,i$ 任意得 $\\nabla{}u\\equiv0$.<br><br>机制: 非常数调和函数靠边界值维持, 全空间没有边界, 而内部估计的界随 $R$ 变小, 半径可取到无穷, 导数只能为零.<br><br>界不能去掉: $u=x_1$ 全空间调和但无界; $u=\\sin{}x_1e^{x_2}$ 在 $\\mathbb{R}^2$ 调和也无界. 二维这条定理与\"有界整函数必为常数\"相呼应, 是同一定理的两个说法."),

("pde::2",
 "球上的局部 Harnack 不等式是什么? $3^n$ 怎么来的? 证明中非负性起什么作用?",
 "$u\\ge0$ 在 $\\Omega$ 调和, $B_{4r}(z)\\subset\\Omega$, 则任意 $x,y\\in{}B_r(z)$ 有 $u(x)\\le3^nu(y)$: 同一小块上非负调和函数的值相差不超过 $3^n$ 倍.<br><br>关键是用同一个球同时估 $u(x)$ 与 $u(y)$: 若 $q\\in{}B_r(x)$, 则 $|q-y|\\le|q-x|+|x-z|+|z-y|<3r$, 故 $B_r(x)\\subset{}B_{3r}(y)\\subset{}B_{4r}(z)$.<br><br>非负性使积分区域扩大时不等号方向不变: $u(x)=\\frac{1}{\\alpha_nr^n}\\int_{B_r(x)}u\\le\\frac{1}{\\alpha_nr^n}\\int_{B_{3r}(y)}u=3^n\\fint_{B_{3r}(y)}u=3^nu(y)$.<br><br>$3^n$ 与 $u$ 无关, 在平移与相似缩放下不变, 这正是它能沿球链乘起来用 (下一张卡) 的原因; 一般调和函数没有这种比例不变性."),

("pde::2",
 "Harnack 不等式在紧集上怎么得到? 为什么要先造 $K'$? 常数 $C$ 依赖什么?",
 "区域 $\\Omega$, 紧集 $K\\subset\\Omega$, 存在只依赖 $\\Omega,K$ 的 $C$ 使非负调和 $u$ 满足 $\\sup_Ku\\le{}C\\inf_Ku$.<br><br>局部 $3^n$ 要变成全局常数, 必须同时控制覆盖球的最大半径与连接两点所需的球数. 取 $p_1,\\cdots,p_m$ 与 $r_0$ 使 $K\\subset\\bigcup{}B_{r_0}(p_j)$ 且 $B_{4r_0}(p_j)\\subset\\Omega$; 再把每个 $p_j$ 与固定 $x_*$ 的路径并上, 得包含 $K$ 的连通紧集 $K'$; 由 $\\operatorname{dist}(K',\\partial\\Omega)>0$ 取 $r\\le{}r_0$ 使一切 $z\\in{}K'$ 满足 $B_{4r}(z)\\subset\\Omega$, 再用有限个 $B_r(z_l)$ 覆盖 $K'$.<br><br>连通性保证任意点可由一串相接的球连起来, 球数至多 $N$; 沿链逐次用 $3^n$ 得 $u(x)\\le(3^n)^Nu(y)$, 取 $C=3^{nN}$.<br><br>$C$ 依赖 $K$ 离边界的距离与链长, 不能对所有紧集统一; 但固定比例的同心球之间只依赖维数."),

("pde::2",
 "单调调和函数列的 Harnack 收敛定理怎么证? 单点有界为什么足够? 极限的调和性靠什么?",
 "$u_1\\le{}u_2\\le\\cdots$ 在 $\\Omega$ 调和, 若存在 $x_0$ 使 $\\{u_k(x_0)\\}$ 有上界, 则 $u_k$ 在每个紧子集上一致收敛到调和函数.<br><br>单调有上界故 $\\{u_k(x_0)\\}$ 收敛. 对 $k\\ge{}j$ 有 $u_k-u_j\\ge0$ 且调和, 这就是能用 Harnack 的地方: $0\\le\\sup_K(u_k-u_j)\\le{}C(K)(u_k(x_0)-u_j(x_0))\\to0$ (必要时把 $x_0$ 并入 $K$).<br><br>故 $\\{u_k\\}$ 在 $K$ 上一致 Cauchy, 从而一致收敛; 任意紧集都能并入 $x_0$ 后照做. 极限的调和性由\"局部一致极限仍调和\"给出.<br><br>用途: Perron 方法里调和提升给出单调调和列, 这条定理把单点有界换成球内的一致收敛, 是存在性证明的最后一步."),

("pde::2",
 "非负调和函数的梯度估计是什么? 证明中为什么取 $\\xi=\\nabla{}u/|\\nabla{}u|$? 非负性用在哪里? 单侧有界的 Liouville 定理怎么由它得出?",
 "$u\\ge0$ 调和, $B_R(x)\\subset\\Omega$, 则 $|\\nabla{}u(x)|\\le\\frac{n}{R}u(x)$: 非负把梯度的界压到函数值本身, 这是 Harnack 一族估计的核心.<br><br>若梯度为零结论显然; 否则取单位方向 $\\xi=\\nabla{}u/|\\nabla{}u|$, 使 $D_\\xi{}u(x)=|\\nabla{}u(x)|$, 把模长问题化成一个方向导数问题, 而方向导数仍调和, 可用平均值加散度定理: $D_\\xi{}u(x)=\\frac{1}{\\alpha_nR^n}\\int_{\\partial{}B_R}u\\,\\nu\\cdot\\xi$.<br><br>非负性使 $|\\nu\\cdot\\xi|\\le1$ 可以直接去掉: $|\\nabla{}u|\\le\\frac{1}{\\alpha_nR^n}\\int_{\\partial{}B_R}u=\\frac{\\omega_nR^{n-1}}{\\alpha_nR^n}u(x)=\\frac{n}{R}u(x)$.<br><br>单侧有界: $u\\ge{}m$, 令 $v=u-m\\ge0$, 对任意 $R$ 有 $|\\nabla{}u(x)|\\le\\frac{n}{R}v(x)$, 令 $R\\to\\infty$ 得 $\\nabla{}u=0$, 故 $u$ 是常数; 有上界时对 $-u$ 用. 用途: 研究渐近行为时局部放大得全空间的极限方程, 若极限解单侧有界即可判为常数."),

("pde::2",
 "径向调和函数满足什么方程? 二维与高维的通解各是什么? 为什么常数 $C_2$ 不带点源信息?",
 "设 $u(x)=v(r)$, $r=|x|$, 则 $D_iu=v'x_i/r$, $D_i^2u=v''x_i^2/r^2+v'(1/r-x_i^2/r^3)$, 求和得径向 Laplace 方程 $v''+\\frac{n-1}{r}v'=0$.<br><br>令 $w=v'$, 则 $w'=-(n-1)w/r$, 故 $w=Cr^{1-n}$, 再积一次: $n=2$ 时 $v=C_1\\log{}r+C_2$; $n\\ge3$ 时 $v=\\frac{C_1}{2-n}r^{2-n}+C_2$.<br><br>$C_2$ 在全空间调和不携带奇性, 与点源无关; $C_1$ 由点源强度 (即球面通量) 定, 这正是下一张基本解归一化的由来."),

("pde::2",
 "基本解的两个公式是什么? 通量归一化怎么算出来? $\\Gamma$, $|\\nabla\\Gamma|$, $|D^2\\Gamma|$ 的局部可积性各如何?",
 "$n=2$: $\\Gamma=\\frac{1}{2\\pi}\\log\\frac{1}{|x|}$; $n\\ge3$: $\\Gamma=\\frac{1}{(n-2)\\omega_n|x|^{n-2}}$, 三维即 $\\frac{1}{4\\pi|x|}$. 原点附近一律 $\\Gamma\\to+\\infty$ (二维在 $|x|>1$ 时取负值, 但奇性方向不变).<br><br>通量: $|x|=r$ 上 $D_r\\Gamma=-\\frac{1}{\\omega_nr^{n-1}}$, 乘以球面面积 $\\omega_nr^{n-1}$ 得 $-\\int_{\\partial{}B_r}D_r\\Gamma=1$: 单位点源强度, 与维数无关.<br><br>可积性: $\\Gamma\\in{}L^1_{loc}$, $|\\nabla\\Gamma|\\in{}L^1_{loc}$, $|D^2\\Gamma|\\notin{}L^1_{loc}$. 理由在体积元: 在原点附近三者分别按 $r^{2-n}$, $r^{1-n}$, $r^{-n}$ 增长, 乘 $r^{n-1}$ 后径向被积函数为 $O(r)$, $O(1)$, $O(r^{-1})$; 二维对数奇性不改变前两项.<br><br>互易性: $\\Gamma(y-x)=\\Gamma(x-y)$, 故 $\\Gamma$ 既可读作 $y$ 处单位电荷在 $x$ 处的电位, 也可读作反向, 这个对称性后面用来证明 Green 函数的对称性."),

("pde::2",
 "$-\\Delta\\Gamma=\\delta_0$ 在分布意义下怎么证? 为什么要挖去小球? 两项边界积分的命运为什么不同?",
 "对任意 $\\phi\\in{}C_c^\\infty$, 要证 $\\int\\Gamma\\Delta\\phi=-\\phi(0)$. $\\Delta\\Gamma=0$ 只在原点外成立, 但 $\\Gamma$ 在原点不可微, 故先取 $R$ 使 $\\operatorname{supp}\\phi\\subset{}B_R$, 在穿孔球 $B_R\\setminus{}B_r$ 上用 Green 第二恒等式, 再令 $r\\to0$.<br><br>外边界上 $\\phi$ 与 $\\nabla\\phi$ 为零且 $\\Delta\\Gamma=0$, 只剩内球面 $\\partial{}B_r$ 上的两项, 内法向 $\\nu=-x/r$, $D_\\nu\\Gamma=\\frac{1}{\\omega_nr^{n-1}}$.<br><br>第一项 $\\int\\Gamma{}D_\\nu\\phi=O(r)$ (二维 $O(r|\\log{}r|)$), 趋于零, 因为 $\\Gamma$ 的奇性弱于 $D_\\nu\\phi$ 的界; 第二项 $-\\int\\phi{}D_\\nu\\Gamma=-\\fint_{\\partial{}B_r}\\phi\\to-\\phi(0)$, 因为 $D_\\nu\\Gamma$ 的积分恰是 1, 作用是取平均.<br><br>$\\Gamma\\in{}L^1_{loc}$ 保证左端能从穿孔球回到整个 $B_R$. 结论: 奇点处的源强完全由内球面通量显现, 这就是\"单位源集中在原点\"的分布表述."),

("pde::2",
 "Newton 位势怎么定义? 为什么它与 $\\Delta{}u=f$ 的关系只能算形式推导? 局部可积核与有界密度的卷积为什么连续?",
 "$u_0(x)=Nf(x)=-\\int_\\Omega\\Gamma(x-y)f(y)dy$, $\\Omega$ 有界, $f\\in{}L^\\infty$: 每个 $x$ 都是有限积分 (靠 $\\Gamma$ 局部可积); 只设 $f\\in{}L^1$ 一般只能保证几乎处处定义, 故点态正则性定理都要求连续或可积密度.<br><br>形式推导 $\\Delta{}u_0=\\int\\delta(x-y)f(y)dy=f(x)$ 只解释符号来源, 不能当证明: 交换求导与积分需要 $D^2\\Gamma$ 可积, 而它恰恰不可积.<br><br>连续性 (引理 2.5.7): 在紧集 $Q$ 上取 $E=\\{x-y\\}$ 紧, $K\\in{}L^1(E)$, 用连续函数 $K_\\epsilon$ 在 $L^1$ 中逼近它, 则 $F_\\epsilon$ 连续 (一致连续 + $f$ 有界), 且 $\\sup_Q|F-F_\\epsilon|\\le\\|f\\|_\\infty\\epsilon$, 故 $F$ 是一致极限, 连续.<br><br>物理: 连续电荷分布的电势由点电荷电势叠加, Newton 位势做的就是这件事, Green 函数再把边界影响加进来."),

("pde::2",
 "Newton 位势的 $C^1$ 正则性怎么证? 正则化核 $\\Gamma_\\epsilon$ 为什么取二次内插? 两项误差阶各是多少?",
 "$f\\in{}C(\\overline\\Omega)$ 时 $u_0\\in{}C^1(\\mathbb{R}^n)$ 且 $D_iu_0(x)=\\frac{1}{\\omega_n}\\int_\\Omega\\frac{x_i-y_i}{|x-y|^n}f(y)dy$: 奇性核的导数可作为弱奇核直接积分.<br><br>取 $\\Gamma_\\epsilon=\\Gamma(\\epsilon)+\\frac{\\epsilon^2-|x|^2}{2\\omega_n\\epsilon^n}$ ($|x|\\le\\epsilon$), 外侧等于 $\\Gamma$. 二次内插使函数值与一阶径向导数在 $|x|=\\epsilon$ 处都吻合, 故 $\\Gamma_\\epsilon\\in{}C^1$, 可在积分号下求导.<br><br>在 $|z|<\\epsilon$ 内 $\\Gamma-\\Gamma_\\epsilon\\ge0$ 且径向导数为负, 球坐标积分给出 $\\int_{B_\\epsilon}(\\Gamma-\\Gamma_\\epsilon)=\\frac{\\epsilon^2}{2(n+2)}$, 故 $|u_\\epsilon-u_0|\\le\\frac{\\epsilon^2}{2(n+2)}\\|f\\|_\\infty$: 函数值误差 $O(\\epsilon^2)$.<br><br>一阶导数差只在 $|z|<\\epsilon$ 内非零, 满足 $|D_i\\Gamma_\\epsilon-D_i\\Gamma|\\le\\frac{1}{\\omega_n}(\\frac{|z|}{\\epsilon^n}+\\frac{1}{|z|^{n-1}})$, 球坐标积分给 $\\frac{n+2}{n+1}\\omega_n\\epsilon$, 故 $D_iu_\\epsilon$ 一致收敛到连续极限: 导数误差 $O(\\epsilon)$.<br><br>函数列与一阶导数列都在紧集上一致收敛, 故极限 $C^1$ 且导数就是那个弱奇积分. 提高一阶 (从 $O(\\epsilon^2)$ 到 $O(\\epsilon)$) 说明正则化只能换到一阶导数, 这正是为什么 $\\Delta{}u_0=f$ 要单独证."),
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
