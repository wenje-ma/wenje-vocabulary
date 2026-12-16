# -*- coding: utf-8 -*-
"""重建 第四批: 第 2 章 2.5.11-2.12. 默认 dry-run, NEW-PDE4 才落库."""
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "NEW-PDE4"))

CARDS = [
("pde::2",
 "Newton 位势的二阶可微性与 $\\Delta{}u_0=f$ 怎么证? 为什么不能直接在原积分里求二阶导? 内球面积分最后给出什么?",
 "$f\\in{}C^1(\\overline\\Omega)$ 时 $u_0\\in{}C^2(\\Omega)$ 且 $\\Delta{}u_0=f$. $D_{ij}\\Gamma$ 按 $|x-y|^{-n}$ 增长, 乘体积元后仍像 $r^{-1}$, 不是绝对可积核, 故不能直接求导.<br><br>第一步, 用分部积分把一阶导数转到 $f$ 上: $D_{y_i}\\Gamma(x-y)=-\\Gamma_i(x-y)$, 在挖去小球的 $\\Omega_r$ 上分部积分, 内球面项 $O(r)$ 消失 ($\\Gamma$ 奇性弱于面积), 被挖掉的两块体积分由 $\\Gamma,|\\nabla\\Gamma|$ 局部可积趋于零, 于是 $D_iu_0=-\\int\\Gamma{}D_if+\\int_{\\partial\\Omega}\\Gamma{}f\\nu_i$.<br><br>第二步, 体积项已是密度 $D_if$ 的 Newton 位势, 可再用 $C^1$ 定理; 边界积分核无奇性, 可在积分号下求导, 得 $u_0\\in{}C^2$.<br><br>第三步, $i=j$ 求和后外边界项恰好抵消, 内球面 $D_{\\nu^r}\\Gamma=\\frac{1}{\\omega_nr^{n-1}}$, 故 $\\Delta{}u_0=\\lim_{r\\to0}\\fint_{\\partial{}B_r(x)}f=f(x)$: 二阶导数不可积的奇性, 在该处被平均还原成函数值.<br><br>更精细的 Schauder 估计可把 $f\\in{}C^1$ 减弱为局部 Hölder 连续."),

("pde::2",
 "Newton 位势在无穷远处怎么衰减? 二维为什么必须单独特判?",
 "紧支可积的 $f$, $Nf=-\\Gamma*f$. $n\\ge3$ 时 $|x-y|/|x|\\to1$ 关于 $y$ 一致, 故 $Nf(x)=O(|x|^{2-n})$: 衰减到零.<br><br>二维时 $\\log|x-y|=\\log|x|+O(|x|^{-1})$, 故 $Nf(x)=\\frac{M}{2\\pi}\\log|x|+O(|x|^{-1})$, $M=\\int_{\\mathbb{R}^2}f$: 一般会像 $\\log|x|$ 一样增长, 只有总源强 $M=0$ 才有更好衰减.<br><br>后果: 高维全空间问题可以直接要求在无穷远趋于零, 二维则必须单独处理那个对数项, 否则解无界. 这与 2.8 节外问题唯一性的维数差异同源."),

("pde::2",
 "有了特解怎么解一般边值问题? 球内常源问题的解是什么? 为什么同一方程的解有很多个?",
 "$u_0=Nf$ 满足 $\\Delta{}u_0=f$ 但一般 $u_0|_{\\partial\\Omega}\\ne{}g$, 故令 $u=u_0+v$, $v$ 满足 $\\Delta{}v=0$, $v|_{\\partial\\Omega}=g-u_0$: 内部源项用 Newton 位势处理, 修正后的边值用调和问题处理. Green 函数随后把这两步并成一个公式.<br><br>球内常源: $\\Delta|x|^2=2n$ 给 $\\Delta(|x|^2/2n)=1$, 再减常数使球面为零, $u=(|x|^2-R^2)/(2n)$; 弱极值原理保证唯一. 温度版 $\\Delta{}T=-q_0/k$ 给 $T=\\frac{q_0}{2nk}(R^2-|x|^2)$, 最高温在球心且与 $R^2$ 成正比, 说明尺寸放大后内部更难散热.<br><br>同一方程加任一调和函数仍是解, 内部方程管不到这个自由度, 正是边界条件与无穷远条件在排它."),

("pde::2",
 "两个 Green 恒等式是什么? 基本解表示公式怎么来? 表示式里出现了哪两类边界数据, 由此引出什么对象?",
 "第一恒等式 $\\int{}v\\Delta{}u+\\int\\nabla{}u\\cdot\\nabla{}v=\\int_{\\partial\\Omega}vD_\\nu{}u$; 交换再相减得第二恒等式 $\\int(v\\Delta{}u-u\\Delta{}v)=\\int_{\\partial\\Omega}(vD_\\nu{}u-uD_\\nu{}v)$.<br><br>表示公式: 固定 $x$, 先挖去 $B_r(x)$ 再令 $r\\to0$, 在 $\\Omega_r$ 上对 $u$ 与 $\\Gamma(x-y)$ 用第二恒等式 ($\\Delta_y\\Gamma=0$); 内球面第一项 $\\to0$, 第二项 $-\\fint_{\\partial{}B_r(x)}u\\to-u(x)$, 移项即 $u(x)=-\\int_\\Omega\\Gamma\\Delta{}u+\\int_{\\partial\\Omega}\\Gamma{}D_\\nu{}u-\\int_{\\partial\\Omega}uD_{\\nu}\\Gamma$.<br><br>三项数据: 内部源 $\\Delta{}u$, 边界 $u$, 边界 $D_\\nu{}u$. Dirichlet 问题只给前两项, 未知的 $D_\\nu{}u$ 必须消掉, 这就是要引入 Green 函数的原因.<br><br>两个边界积分也预示两类位势: 以 $D_\\nu{}u$ 为密度的是单层位势, 以 $u$ 为密度, 核含法向导数的是双层位势."),

("pde::2",
 "Green 函数怎么构造? $D_\\nu{}u$ 那一项为什么能消掉? Poisson 核是什么?",
 "固定 $x$, 若存在 $\\Phi(x,\\cdot)\\in{}C^2\\cap{}C^1$ 满足 $\\Delta_y\\Phi=0$ 且 $\\Phi=-\\Gamma(x-y)$ 于边界, 则 $G=\\Gamma+\\Phi$: 在 $\\Omega\\setminus\\{x\\}$ 内调和, 边界为零.<br><br>对 $u$ 与 $\\Phi$ 用第二恒等式再加到表示公式上: 边界上 $\\Phi=-\\Gamma$, 两式里含 $D_\\nu{}u$ 的项正好符号相反抵消, 剩下 $u(x)=-\\int_\\Omega{}Gf-\\int_{\\partial\\Omega}gD_{\\nu}G$.<br><br>定义 Poisson 核 $K=-D_{\\nu_y}G$, $f=0$ 时 $u(x)=\\int_{\\partial\\Omega}K(x,y)g(y)dS$: 边界数据按核加权平均得到内部值.<br><br>静电图像: $\\Gamma$ 是 $x$ 处点源的自由空间电势, $\\Phi$ 是边界感应电荷的附加电势, 二者之和在接地边界上为零."),

("pde::2",
 "Green 函数的三条性质各怎么证? 对称性为什么物理上是互易? Harnack 论证怎么给出强极值原理?",
 "唯一: 两个校正函数之差的调和且边界为零, 弱极值原理逼它恒零.<br><br>对称: 同时挖去 $B_r(x),B_r(y)$, 对 $G(x,\\cdot)$ 与 $G(y,\\cdot)$ 用第二恒等式, 外边界为零故只剩两个内球面; $\\partial{}B_r(x)$ 上只有 $a$ 有奇性, 该积分 $\\to-G(y,x)$, 另一个 $\\to{}G(x,y)$, 相加为零即 $G(x,y)=G(y,x)$. 物理上: 在 $x$ 放源在 $y$ 观测, 与反过来, 值相同; 分析上是积分算子自伴性的来源.<br><br>严格正: 奇点附近 $\\Gamma\\to+\\infty$ 压过有界的 $\\Phi$, 故小邻域内正; 在 $\\Omega\\setminus{}B_r(x)$ 上 $G$ 调和, 边界零, 内球面正, 弱最小值原理给非负. 再用 Harnack 排零点: 若 $G(x,y_0)=0$, 对 $\\{y_0,y\\}$ 用 $0\\le{}G(x,y)\\le{}C(K)G(x,y_0)=0$, 与邻域内严格正矛盾.<br><br>同一 Harnack 论证也给强极值原理: 内点取最小值 $m$ 时 $v=u-m\\ge0$ 且 $v(x_0)=0$, 对 $\\{x_0,y\\}$ 用不等式得 $v(y)\\le{}Cv(x_0)=0$, 故 $u\\equiv{}m$."),

("pde::2",
 "Poisson 核为什么非负? 归一化怎么证? 归一化意味着什么?",
 "$K\\ge0$: 对边界点 $y$ 与小区间 $t$, 由外法向指向内, $y-t\\nu_y\\in\\Omega$, 由 $G\\ge0$ 及边界值为零得 $G(x,y-t\\nu_y)-G(x,y)\\ge0$; 除以 $t$ 令 $t\\to0^+$, 左端是 $-D_{\\nu_y}G=K$, 故 $K\\ge0$.<br><br>归一化: 取 $u\\equiv1$ ($f=0$, $g=1$) 代入 Green 表示公式, 得 $\\int_{\\partial\\Omega}K(x,y)dS=1$.<br><br>合起来: $u(x)$ 是边界数据关于概率核 $K(x,\\cdot)$ 的加权平均, 这与平均值性质同构; 概率解释见 2.11 节的调和测度."),

("pde::2",
 "半空间的 Green 函数怎么用镜像构造? Poisson 核为什么是 $2x_n/(\\omega_n|x-y|^n)$? 归一化怎么算?",
 "对 $x=(x',x_n)$ 取反射 $x^*=(x',-x_n)$, $y_n=0$ 时 $|x-y|=|x^*-y|$, 故 $G=\\Gamma(x-y)-\\Gamma(x^*-y)$: 第二项奇点在下半空间, 在 $\\mathbb{R}^n_+$ 内调和, 边界上两项相消为零.<br><br>半空间外法向 $\\nu=(0,\\cdots,0,-1)$, 故 $K=-D_\\nu{}G=D_{y_n}G|_{y_n=0}$; 由 $D_{y_n}\\Gamma=(x_n-y_n)/(\\omega_n|x-y|^n)$ 且 $y_n=0$ 得 $K=2x_n/(\\omega_n|x-y|^n)$.<br><br>镜像法只把虚拟奇点放到区域外, 不动区域内的方程, 只负责消掉边界值.<br><br>归一: 代换 $z=(x'-y')/x_n$ 把含 $x_n$ 的核标准化, $dy'=x_n^{n-1}dz$, $|x-y|^2=x_n^2(1+|z|^2)$, 得 $\\frac{2}{\\omega_n}\\int(1+|z|^2)^{-n/2}dz$; 球坐标与 Beta 函数算得该积分为 $\\omega_n/2$, 故归一为 1."),

("pde::2",
 "半空间有界 Dirichlet 问题的解怎么给? 边界连续性的远近两块分别怎么估? 唯一性为什么要奇反射?",
 "$u(x)=\\int_{\\mathbb{R}^{n-1}}\\frac{2x_n}{\\omega_n(|x'-y'|^2+x_n^2)^{n/2}}g(y')dy'$: $C^\\infty$, 调和 (核关于 $x$ 调和), $\\sup|u|\\le\\sup|g|$ (非负 + 归一).<br><br>边界极限: 先用归一化写 $u(x)-g(x_0')=\\int{}K(g(y')-g(x_0'))$. 近处 $|y'-x_0'|<\\delta$ 由连续性误差小于 $\\epsilon$; 远处 $|x-x_0|<\\delta/2$ 时 $|x-y|\\ge\\frac12|y'-x_0'|\\ge\\delta/2$, 故 $K\\le\\frac{2^{n+1}x_n}{\\omega_n|y'-x_0'|^n}$, 而 $|y'-x_0'|^{-n}$ 在远处可积, 该积分随 $x_n\\to0$ 趋于零.<br><br>唯一性: 两解之差 $w$ 有界调和, 奇反射延拓到全空间后连续; 逐点验证球面平均 (球心在边界时奇对称使正负抵消, 平均为零), 由逆定理它是全空间调和, 再由有界 Liouville 得常数, 边界为零故恒零."),

("pde::2",
 "半平面取 $g=\\mathbf{1}_{(0,\\infty)}$ 得到什么解? 等值线是什么形状? 这说明边界间断有什么后果?",
 "$u=\\frac{x_2}{\\pi}\\int_0^\\infty\\frac{dy}{(x_1-y)^2+x_2^2}=\\frac1\\pi(\\frac\\pi2+\\arctan\\frac{x_1}{x_2})=\\frac{\\mathrm{Arg}(x_1+ix_2)}{\\pi}$: 解就是极角除以 $\\pi$.<br><br>等值线是从原点出发的射线, 因 $u$ 只依赖角度; 原点处边界数据的跳跃被\"抹\"成整个区域里的角度分布.<br><br>说明: 即使边界数据只在一个点间断, 其影响仍传播到整个区域, 只是被平滑成连续函数; 这与热方程\"瞬时抹平\"不同, 这里是几何上的加权平均.<br><br>教训: Perron 方法能取到连续边值, 但间断数据对应的解在角点附近有固定的奇异角结构, 不是靠正则性假设能消掉的."),

("pde::2",
 "四分之一平面的 Green 函数为什么用三个镜像? 符号怎么定? 两段边界上的核为何要分开算? 角点极限存在与否怎么判?",
 "$Q=\\{x_1>0,x_2>0\\}$, 取 $x^{(1)}=(-x_1,x_2)$, $x^{(2)}=(x_1,-x_2)$, $x^{(3)}=(-x_1,-x_2)$, 均在 $Q$ 外, 故 $G_Q=\\Gamma(x-y)-\\Gamma(x^{(1)}-y)-\\Gamma(x^{(2)}-y)+\\Gamma(x^{(3)}-y)$.<br><br>符号由需消去的边界值决定: 每次反射换来一个镜像项, $y_2=0$ 时 $|x-y|=|x^{(2)}-y|$ 且 $|x^{(1)}-y|=|x^{(3)}-y|$, 两项相消; $y_1=0$ 时同理; 四重项的正负号是让两次消去互不破坏.<br><br>两段边界外法向不同 ($y_2=0$ 上 $\nu=(0,-1)$, $y_1=0$ 上 $\nu=(-1,0)$), 故 $K_Q$ 要分两段算: 在 $y_2=0$ 上 $K=\\frac{x_2}{\\pi}[\\frac{1}{(x_1-y_1)^2+x_2^2}-\\frac{1}{(x_1+y_1)^2+x_2^2}]$, 在 $y_1=0$ 上把 $x_2,y_2$ 换成 $x_1,y_1$ 的对应式.<br><br>角点: 用奇延拓把两个积分写成半空间形式, 常数部分算得 $\\frac2\\pi\\arctan\\frac{x_1}{x_2}$ 与 $\\frac2\\pi\\arctan\\frac{x_2}{x_1}$, 和为 1. 若两侧极限 $c_1,c_2$ 相等则 $u\\to{}c$; 不等时沿 $x_1=x_2$ 趋于 $(c_1+c_2)/2$, 沿 $x_2/x_1\\to0$ 趋于 $c_1$, 整体极限不存在."),

("pde::2",
 "球上的 Green 函数怎么由反演得到? 比例恒等式起什么作用? 球 Poisson 核是什么? $x=0$ 处它退回什么?",
 "取 $x^*=\\frac{R^2}{|x|^2}x$, $a=\\frac{|x|}{R}$; $|y|=R$ 时恒有 $a|y-x^*|=|x-y|$ (平方展开即得), 故 $G=\\Gamma(x-y)-\\Gamma(a(y-x^*))$ 在球面上为零, 第二项奇点在球外.<br><br>比例恒等式的作用: 它把两个基本解在球面上对齐, 使相消成立; 反演保射线且 $|x||x^*|=R^2$ 是它的几何含义.<br><br>对 $y$ 求外法向导数得 $D_{\\nu}G=-\\frac{R^2-|x|^2}{\\omega_nR|x-y|^n}$, 故 $K_R=\\frac{R^2-|x|^2}{\\omega_nR|x-y|^n}$.<br><br>解为 $u(x)=\\frac{R^2-|x|^2}{\\omega_nR}\\int_{\\partial{}B_R}\\frac{g(y)}{|x-y|^n}dS$; $x=0$ 时化为 $\\fint_{\\partial{}B_R}g$, 正是球面平均值性质——Poisson 公式是平均值性质从球心到一般内点的推广.<br><br>边界取值的证明与半空间同构: 归一化 + 近处连续 + 远处 $R^2-|x|^2\\to0$; 唯一性由弱极值原理."),

("pde::2",
 "上半球的两类 Green 函数怎么由整球得到? 和与差各对应哪种边值? 平底核与半空间核有什么关系?",
 "上半球 $B_R^+$, 边界分球面 $S_R^+$ 与平底 $D_R$. 取平面反射 $x^-=(x',-x_n)$, 与反演可交换 ($(x^-)^*=(x^*)^-$). 记整球 Green 为 $G_R$, 则 $G_D=G_R(x,y)-G_R(x^-,y)$ 在 $S_R^+$ 与 $D_R$ 上都为零, 是 Dirichlet Green 函数; $G_{\\mathrm{mix}}=G_R+G_R(x^-,\\cdot)$ 在球面为零, 在平底 $D_{\\nu}G_{\\mathrm{mix}}=0$.<br><br>符号规则: 要消去函数值取差, 要消去法向导数取和; 平底反射使两个法向导数差一个符号, 相加才归零.<br><br>注意 $G_{\\mathrm{mix}}$ 是\"球面 Dirichlet, 平底 Neumann\"的混合问题, 不是整个边界 Neumann.<br><br>平底核: 外法向 $(0,\\cdots,0,-1)$, $K_{D_R}=D_{y_n}G_D|_{y_n=0}=2D_{y_n}G_R|_{y_n=0}$, 化成 $\\frac{2x_n}{\\omega_n}(\\frac{1}{|x-y|^n}-\\frac{R^n}{|x|^n|y-x^*|^n})$. $R\\to\\infty$ 时第二项消失, 回到半空间核 $2x_n/(\\omega_n|x-y|^n)$."),

("pde::2",
 "球内显式 Harnack 不等式怎么得到? 为什么先取 $\\rho<R$ 再令 $\\rho\\to{}R^-$? 它对 Liouville 定理有什么用处?",
 "非负调和, $|x|=r<R$: $\\frac{R^{n-2}(R-r)}{(R+r)^{n-1}}u(0)\\le{}u(x)\\le\\frac{R^{n-2}(R+r)}{(R-r)^{n-1}}u(0)$.<br><br>题设只在开球内调和, 故先取 $\\rho\\in(r,R)$ 在 $B_\\rho$ 上用 Poisson 公式, 最后令 $\\rho\\to{}R^-$, 这样不必假设 $u$ 连续到球面.<br><br>对 $|y|=\\rho$ 有 $\\rho-r\\le|x-y|\\le\\rho+r$ 且 $\\rho^2-r^2=(\\rho-r)(\\rho+r)$, 故核被 $\\frac{\\rho^2-r^2}{\\omega_n\\rho(\\rho+r)^n}$ 与 $\\frac{\\rho^2-r^2}{\\omega_n\\rho(\\rho-r)^n}$ 上下夹住; 乘 $u\\ge0$ 积分, 再用 $u(0)=\\frac{1}{\\omega_n\\rho^{n-1}}\\int_{\\partial{}B_\\rho}u$, 即得 $\\rho$ 版, 取极限.<br><br>全空间非负调和时固定 $x$ 令 $R\\to\\infty$, 两侧系数都趋于 1, 得 $u(x)=u(0)$: 这是单侧有界 Liouville 的另一证明."),

("pde::2",
 "圆盘 Poisson 公式怎么化成 Fourier 级数? $(r/R)^k$ 因子说明什么? 二次球面边值那个例子的解法要点是什么?",
 "令 $x=re^{i\\theta}$, $y=Re^{i\\phi}$, 则 $|x-y|^2=R^2-2Rr\\cos(\\theta-\\phi)+r^2$, $dS=Rd\\phi$, 核化为 $\\frac{R^2-r^2}{R^2-2Rr\\cos{}t+r^2}=1+2\\sum_{k\\ge1}(r/R)^k\\cos{}kt$ (几何级数求和).<br><br>代入得 $u(re^{i\\theta})=\\frac{a_0}{2}+\\sum_{k\\ge1}(r/R)^k(a_k\\cos{}k\\theta+b_k\\sin{}k\\theta)$, 其中 $a_k,b_k$ 是 $g$ 的 Fourier 系数: 这就是圆盘上调和函数的分离变量表示.<br><br>$(r/R)^k$ 说明高频成分在内部衰减更快: 边界的小尺度振荡传不深, 这正是\"热\"的平滑在稳态几何里的对应.<br><br>例 $u|_{|y|=R}=y_1^2$: 猜 $x_1^2+c(R^2-|x|^2)$, 由 $\\Delta{}x_1^2=2$, $\\Delta(R^2-|x|^2)=-2n$ 定 $c=1/n$, 得 $u=x_1^2+\\frac{R^2-|x|^2}{n}$; 用唯一性收尾. 关键是同时用方程与边界检查候选, 不是猜中.<br><br>二维单位圆盘化为 $u=1+\\frac{x^2-y^2}{2}$, 与 $\\cos^2\\theta=\\frac12+\\frac12\\cos2\\theta$ 的 Fourier 结果互证; $u(0)=R^2/n$ 也与平均值性质一致."),

("pde::2",
 "可去奇点定理的条件与证法是什么? 比较函数为什么取 $M_r\\Gamma(y)/\\Gamma(re_1)$? 为什么 $o(\\Gamma)$ 不能删?",
 "$u$ 在穿孔球内调和且 $u=o(\\Gamma)$ ($x\\to0$), 则可定义 $u(0)$ 使其成为整个球内调和函数; 特例是有界调和函数的孤立奇点必可去.<br><br>先取 $\\rho$ 使 $\\Gamma>0$, 由球 Dirichlet 定理造 $h$ 在 $B_\\rho$ 调和且 $h=u$ 于 $\\partial{}B_\\rho$; 令 $w=h-u$, 只需证 $w\\equiv0$.<br><br>取 $M_r=\\max_{\\partial{}B_r}|w|$, 造 $\\phi_r=M_r\\Gamma(y)/\\Gamma(re_1)$: 分母选 $\\Gamma(re_1)$ 是为了让 $\\phi_r=M_r$ 于 $\\partial{}B_r$ 恰好压住 $w$, 在外球面 $\\phi_r\\ge0=w$. 对 $w-\\phi_r$ 与 $-w-\\phi_r$ 分别用弱最大值原理, 得 $|w|\\le\\phi_r$.<br><br>固定 $x$, 令 $r<|x|$: $|w(x)|\\le(A+\\max_{\\partial{}B_r}|u|)\\frac{\\Gamma(x)}{\\Gamma(re_1)}$, 由 $\\Gamma(re_1)\\to\\infty$ 与 $u=o(\\Gamma)$ 右端趋于零 (这一步就是把增长条件换成可去).<br><br>反例: $\\Gamma$ 本身在穿孔球内调和却不能延拓到原点, 故 $o(\\Gamma)$ 这个尺度条件不能省.<br><br>用途: 2.9.24 用它在穿孔圆盘上排除孤立边界点的边值问题."),

("pde::2",
 "Hopf 引理说什么? 下界 $2^{1-n}(u(0)-u(x_0))/R$ 怎么来? 它为什么正好对应法向差商?",
 "$u$ 在 $B_R$ 调和, 连续到闭球, $x_0\\in\\partial{}B_R$ 是边界最小值点且 $u(0)>u(x_0)$, 则沿内法向 $\\nu=-x_0/R$ 有 $\\liminf_{t\\to0^+}\\frac{u(x_0+t\\nu)-u(x_0)}{t}\\ge2^{1-n}\\frac{u(0)-u(x_0)}{R}>0$; 若内法向导数存在, $D_\\nu{}u(x_0)$ 也满足同一下界.<br><br>令 $v=u-u(x_0)\\ge0$ 且 $v(0)>0$, 归零后就能用非负调和的球内 Harnack 下界; 对 $x=x_0+t\\nu$ ($|x|=R-t$) 有 $v(x)\\ge\\frac{R^{n-2}t}{(2R-t)^{n-1}}v(0)$, 由 $2R-t<2R$ 放大成 $2^{1-n}\\frac{v(0)}{R}t$.<br><br>该下界是到边界距离的一次衰减, 除以 $t$ 就是法向差商, 于是下极限严格正.<br><br>意义: 内部值严格大于边界最小值时, 差商在边界有正的统一下界; 这条是 Neumann 唯一性第一次证明的关键一步 (否则 $D_\\nu{}w=0$ 与 $D_\\nu{}w<0$ 矛盾)."),

("pde::2",
 "外问题为什么必须补无穷远条件? 二维有界与三维衰减的证明各用什么比较函数? 两个反例分别卡在哪?",
 "外部区域 $E=\\mathbb{R}^n\\setminus{}D$, 只给 $\\partial{}E$ 上的值不能定解; 结论是: $n=2$ 时有界解至多一个, $n=3$ 时满足 $u\\to0$ 的解至多一个.<br><br>二维: 记 $M=\\sup_E|w|<\\infty$, 取 $B_{r_0}\\subset{}D$, 造对数比较 $v_R=M\\frac{\\log(|y|/r_0)}{\\log(R/r_0)}$: 内边界 $v_R\\ge0=w$, 外球面 $v_R=M\\ge{}w$, 弱最大值原理给 $|w(x)|\\le{}M\\frac{\\log(|x|/r_0)}{\\log(R/r_0)}$, 令 $R\\to\\infty$ 得 $w(x)=0$. 机制是分母随 $R$ 变大而发散.<br><br>三维: 由 $u\\to0$ 取 $R_0$ 使 $|y|\\ge{}R_0$ 时 $|w|<\\epsilon$, 在 $E\\cap{}B_R$ ($R>R_0$) 上用弱最大值原理得 $|w(x)|\\le\\epsilon$, 令 $\\epsilon\\to0$.<br><br>反例: 二维 $E=\\mathbb{R}^2\\setminus{}B_R$ 中 $w=\\log(|x|/R)$ 调和, 边界为零但无界; 三维球外 $w=1-R/|x|$ 有界, 边界为零, 但不趋于零. 分别说明二维的有界性与三维的衰减性都不可省.<br><br>三维证明对一切 $n\\ge3$ 成立; 二维靠对数比较, 不能搬去高维."),

("pde::2",
 "下调和函数的强最大值原理怎么证? 为什么只证 $E=\\{u=M\\}$ 既开又闭? $C^0$ 下调和的两种定义为何一致?",
 "$\\Delta{}u\\ge0$ 在连通区域内部取得上确界, 则 $u$ 恒为常数.<br><br>$E$ 由连续性相对闭; 取 $x\\in{}E$ 与 $B_R(x)$, 由命题 2.2.6 与 $u\\le{}M$ 得 $0\\le\\fint_{\\partial{}B_r}(u-M)\\le0$, 再乘面积对 $r$ 积分得 $\\int_{B_R}(u-M)=0$; 被积函数连续非正, 故积分为零即 $u\\equiv{}M$ 于 $B_R$, $E$ 开. 连通 + 非空 + 既开又闭 → $E=\\Omega$.<br><br>调和时 $u$ 与 $-u$ 都下调和, 内部取最大或最小都逼成常数; 有界区域上还连续到边界时, 强原理推出弱原理.<br><br>$C^0$ 下调和: 连续且 $u(x)\\le\\fint_{\\partial{}B_r(x)}u$; 由 2.2.6 知 $C^2$ 下调和必是 $C^0$ 下调和, 反过来若 $C^0$ 下调和还属 $C^2$, 用引理 2.2.1 反推 $\\Delta{}u\\ge0$, 两种定义一致."),

("pde::2",
 "$C^0$ 下调和函数的最大值原理怎么证? 局部比较判别为什么与之等价? 后者为什么更好用?",
 "有界区域, $u\\in{}C(\\overline\\Omega)$ 为 $C^0$ 下调和, 则 $\\max_{\\overline\\Omega}u=\\max_{\\partial\\Omega}u$; 若内点取得最大值且 $\Omega$ 连通, 则 $u$ 为常数.<br><br>证法与 2.9.1 同构: 令 $E=\\{u=M\\}$, 对 $x\\in{}E$ 用定义中的局部不等式得 $\\fint_{\\partial{}B_r}(u-M)\\ge0$ 又 $\\le0$, 积分得零, 故 $B_R\\subset{}E$, $E$ 开; 连通给 $E=\\Omega_0$, 再由连续性与该分支边界含于 $\\partial\\Omega$ 得最大值仍在边界.<br><br>局部比较判别: $u$ 是 $C^0$ 下调和, 当且仅当对每个球 $B\\subset\\subset\\Omega$ 与每个 $B$ 内调和, 连续到 $\\partial{}B$ 的 $h$, 若 $u\\le{}h$ 于 $\\partial{}B$ 则 $u\\le{}h$ 于 $B$.<br><br>两向: 下调和时 $u-h$ 下调和且边界 $\le0$, 用最大值原理; 反过来取 $h$ 为 $u|_{\\partial{}B_r(x)}$ 的 Poisson 积分, 由 $u\\le{}h$ 与 $h(x)=\\fint_{\\partial{}B_r}u$ 得局部不等式.<br><br>好处: 判别性定义只用比较, 不必碰 $\\Delta$, 这正是 Perron 方法能在连续函数类上工作的原因."),

("pde::2",
 "下调和函数对 max 与减法封闭吗? 调和提升怎么定义? 三条性质怎么证? 球面上那一处为什么必须单独处理?",
 "$\\max\\{u,v\\}$ 下调和: 在点处不妨设 max 取在 $u$, 则 $u(x)\\le\\fint u\\le\\fint\\max$. $u$ 下调和, $v$ 上调和时 $u-v$ 下调和 (两个不等式相加). 常数两种都算.<br><br>调和提升: $v$ 为 $C^0$ 下调和, $B\\subset\\subset\\Omega$, 令 $V_Bv=h_Bv$ 于 $B$, $=v$ 于 $\Omega\\setminus{}B$, $h_Bv$ 是 $v|_{\\partial{}B}$ 的 Poisson 积分.<br><br>三条性质: 连续且 $V_Bv\\ge{}v$ (由局部比较判别 $h_Bv\\ge{}v$); 仍 $C^0$ 下调和; 单调 ($v\\le{}w$ 则 $V_Bv\\le{}V_Bw$, 由球上弱最大值原理).<br><br>$\\Omega\\setminus{}B$ 内是 $v$ 本身, $B$ 内调和, 都不成问题; 球面 $\\partial{}B$ 上以它为心的小球会同时穿过内外两侧, 不能直接用球内调和性, 于是改用 $V_Bv(x)=v(x)$ 与全局 $V_Bv\\ge{}v$: $V_Bv(x)=v(x)\\le\\fint_{\\partial{}B_r(x)}v\\le\\fint_{\\partial{}B_r(x)}V_Bv$, 衔接处就补上了."),

("pde::2",
 "Perron 类怎么定义? 为什么它非空且有上界? 一维情形为什么上确界就是端点线性插值?",
 "$S_g=\\{v\\in{}C(\\overline\\Omega):v$ 在 $\\Omega$ 内下调和, $v\\le{}g$ 于 $\\partial\\Omega\\}$; 定义 $u=\\sup_{v\\in{}S_g}v(x)$ 为 Perron 解.<br><br>非空: 常数 $m=\\min_{\\partial\\Omega}g\\in{}S_g$; 有上界: 每个 $v\\in{}S_g$ 由最大值原理 $v\\le{}M=\\max_{\\partial\\Omega}g$, 故 $m\\le{}u\\le{}M$, 上确界每点有限.<br><br>一维: $\\Delta=u''$, 下调和即凸; 端点 $g(0)=a$, $g(1)=b$, 凸性给 $v(x)\\le(1-x)v(0)+xv(1)\\le(1-x)a+xb$; 而线性 $\\ell(x)=(1-x)a+xb$ 本身在类里, 故上确界就是 $\\ell$.<br><br>教训: 上确界不是抽象对象. 高维把\"凸函数不超过弦\"换成比较原理, 把\"线性插值\"换成球内调和提升, 构造同构."),

("pde::2",
 "Perron 解为什么在内部调和? 两条逼近列各控制什么? 最后为什么用强最小值原理?",
 "要证 $u$ 在任一 $B\\subset\\subset\\Omega$ 上等于某个调和函数.<br><br>第一条列控制 $x_0$: 取 $v_k\\in{}S_g$ 使 $v_k(x_0)\\to{}u(x_0)$, 令 $w_k=\\max\\{v_1,\\cdots,v_k\\}$, 再提升 $V_k=V_Bw_k$; 则 $V_k\\in{}S_g$, $B$ 内调和, 单调增, $v_k\\le{}w_k\\le{}V_k\\le{}u$, 故 $V_k(x_0)\\to{}u(x_0)$. Harnack 收敛定理给 $V_k\\to{}V$ 局部一致, $V$ 调和, $V\\le{}u$, $V(x_0)=u(x_0)$.<br><br>第二条列同时控制 $z$: 取 $s_k\\in{}S_g$ 使 $s_k(z)\\to{}u(z)$, 令 $\\widehat{}w_k=\\max\\{V_k,s_1,\\cdots,s_k\\}$, $W_k=V_B\\widehat{}w_k$; 则 $W_k\\ge{}V_k$, $W_k\\le{}u$, 且 $W_k(x_0)\\to{}u(x_0)$, $W_k(z)\\to{}u(z)$. 再取 Harnack 极限 $W$.<br><br>于是 $W-V\\ge0$ 在 $B$ 内调和, 内点 $x_0$ 处 $W-V=0$ 是最小值, 强最小值原理逼 $W\\equiv{}V$, 故 $V(z)=u(z)$; $z$ 任意得 $u=V$ 于 $B$.<br><br>结构: 第一次 Harnack 管一个点, 第二次管两个点, 两极限之差用强最小值原理识别."),

("pde::2",
 "障碍函数与正则边界点怎么定义? 正则点处 Perron 解的连续性怎么证? 外球条件怎么给出障碍函数?",
 "$\\xi\\in\\partial\\Omega$ 处若有 $b\\in{}C(\\overline\\Omega)$, $b$ 在 $\\Omega$ 内上调和, $b(\\xi)=0$, $b>0$ 于 $\\overline\\Omega\\setminus\\{\\xi\\}$, 则 $b$ 是障碍函数, $\\xi$ 是正则边界点.<br><br>连续性: 分近远两块. 近处 ($|x-\\xi|<\\delta$) 用 $g$ 连续; 远处 ($\\partial\\Omega\\setminus{}B_\\delta$) 上 $b$ 有正最小值, 取 $C$ 使 $Cb\\ge2M$, $M=\\sup|g|$.<br><br>下界: $v_-=g(\\xi)-\\epsilon-Cb$; $-Cb$ 下调和故 $v_-$ 下调和, 近处 $\\le{}g(\\xi)-\\epsilon\\le{}g$, 远处 $\\le{}g(\\xi)-2M\\le{}g$, 故 $v_-\\in{}S_g$, $u\\ge{}v_-$.<br><br>上界: 对任意 $v\\in{}S_g$, $v-Cb$ 下调和, 在边界上 $\le{}g(\\xi)+\\epsilon$, 用 $C^0$ 弱最大值原理得 $v-Cb\\le{}g(\\xi)+\\epsilon$ 于 $\Omega$, 对 $v$ 取上确界得 $u-Cb\\le{}g(\\xi)+\\epsilon$.<br><br>合起来 $g(\\xi)-\\epsilon-Cb\\le{}u\\le{}g(\\xi)+\\epsilon+Cb$, 令 $x\\to\\xi$ (用 $b\\to0$) 再令 $\\epsilon\\to0$.<br><br>外球: 若 $\overline{B_r(y)}\\cap\\overline\\Omega=\\{\\xi\\}$, 取 $b(x)=\\Gamma(re)-\\Gamma(x-y)$: $y\\notin\\Omega$ 故 $b$ 在 $\\Omega$ 内调和; $|x-y|\\ge{}r$ 且等号只在 $\\xi$, 故 $b(\\xi)=0$, 其余点 $b>0$."),

("pde::2",
 "Perron 存在性定理怎么陈述与证明? 孤立边界点为什么一定不正则? Wiener 判据管什么?",
 "有界区域, 每个边界点正则, $g\\in{}C(\\partial\\Omega)$, 则 $\\Delta{}u=0$, $u=g$ 存在唯一经典解, 就是 Perron 解, 且 $u\\in{}C(\\overline\\Omega)$; 每个边界点满足外球条件时结论成立.<br><br>证: 内部调和由 2.9.15, 边界连续由 2.9.18, 合起来 $u\\in{}C(\\overline\\Omega)$; 唯一性由弱极值原理.<br><br>孤立点: 穿孔圆盘 $\\Omega=B_1\\setminus\\{0\\}$, 边界是外圆周加孤立点 $\\{0\\}$. 若有界经典解在 $0$ 取有限值, 由可去奇点定理可延拓为整个圆盘的调和函数; 延拓后在圆周为零, 故恒零, 不可能再指定 $u(0)=1$. 故 $0$ 不正则.<br><br>外球条件只是正则性的充分条件; 一般刻画用 Wiener 判据, 它看补集在边界点附近的容量."),

("pde::2",
 "Neumann 问题的相容条件是什么? 它对应什么物理平衡? 解的自由度有多大? 圆盘那个例子里零平均与加常数是两回事, 差别在哪?",
 "连通有界光滑区域, $\\Delta{}u=f$, $D_\\nu{}u=g$; 对 $\\Delta{}u=f$ 积分用散度定理立刻得 $\\int_\\Omega{}f=\\int_{\\partial\\Omega}g$: 内部热源总量必须等于边界净热通量.<br><br>若 $u$ 是解, $u+C$ 也是解, 自由度仅此一个常数; 反之要唯一化必须补规范化条件 ($\\int{}u=0$ 或 $u(x^*)=0$).<br><br>圆盘例: $\\Delta{}u=0$, $D_\\nu{}u=\\cos2\\theta$ 于 $\\partial{}B_1$. 边界平均为零, 相容成立 (这是数据能配对的条件); 由 $\\Delta(r^2\\cos2\\theta)=0$ 且 $D_r(r^2\\cos2\\theta)|_{r=1}=2\\cos2\\theta$ 得 $u=\\frac12r^2\\cos2\\theta+C$; 若补 $u(0)=0$ 则 $C=0$.<br><br>两条别混: 零平均是数据相容性, 加常数是解族本身的自由度."),

("pde::2",
 "Neumann 问题为什么只到相差常数? 两个证明各靠什么? 内切球条件在哪一步用?",
 "连通有界光滑区域, 解若存在则任两解差一个常数.<br><br>证法一 (Hopf): $w$ 为差, $\\Delta{}w=0$, $D_\\nu{}w=0$. 若 $w$ 非常数, 强极值原理把最小值推到边界 $x_0$, 且内部 $w>w(x_0)$; 取 $x_0$ 处内切球 $B_r(z)\\subset\\Omega$, 对球内 $w$ 用 Hopf 引理得 $D_{-\\nu}w(x_0)>0$, 即 $D_\\nu{}w(x_0)<0$, 与齐次 Neumann 矛盾. 内切球条件就是为把 Hopf 引理搬到弯曲边界上.<br><br>证法二 (能量): 由 $\\Delta{}w=0$ 与 $D_\\nu{}w=0$, $0=\\int_{\\partial\\Omega}wD_\\nu{}w=\\int_\\Omega(|\\nabla{}w|^2+w\\Delta{}w)=\\int|\\nabla{}w|^2$; 被积非负连续故 $\\nabla{}w=0$, 连通性给常数. 这一证法除散度定理的边界光滑外不依赖内切球.<br><br>讨论最大模估计与数值解时必须先规范化, 否则 $u+C$ 使 $\\sup|u|$ 无从控制."),

("pde::2",
 "上半球的混合 Green 函数能当纯 Neumann 用吗? 为什么不能? Neumann 的存在性与最大模估计难在哪?",
 "不能. $G_{\\mathrm{mix}}$ 只在平底满足 $D_\\nu{}G=0$, 球面仍是 Dirichlet.<br><br>球面边值已经固定了常数自由度, 所以这个混合问题既没有纯 Neumann 的整体相容条件, 也不允许再给解加任意常数; 把它当成整个边界 Neumann 的 Green 函数是误用.<br><br>存在性: Dirichlet 的 Perron 下函数类不能照搬, 因为法向导数条件不是对边界函数值的逐点限制. 广义 Perron 必须把方程与 Neumann 条件一起写进上、下解的定义, 先证含边界条件的比较原理, 再取下解上确界或用上下解夹逼; 还得先满足相容条件, 再用规范化条件从相差常数的解族里选一个.<br><br>最大模: 未规范化时 $\\sup|u|$ 不可能被 $\\sup|f|,\\sup|g|$ 控制. 补 $\\int{}u=0$ 或 $u(x^*)=0$ 后, 结合能量估计, Poincaré 不等式与正则性估计, 或造比较函数, 才得 $\\max|u|\\le{}C(\\sup|f|+\\sup|g|)$, 常数依赖区域, 维数与所选规范化."),

("pde::2",
 "调和测度怎么由 Riesz 表示定理得到? 它与布朗运动什么关系? 平均值, 极值原理, Harnack 在概率上各对应什么?",
 "边界正则的有界区域, 固定 $x$, $g\\mapsto{}u_g(x)$ 是正线性泛函, $u_1=1$, $|u_g|\\le\\sup|g|$; 由 Riesz 表示得边界上唯一概率测度 $\\omega_x$ 使 $u_g(x)=\\int_{\\partial\\Omega}g\\,\\omega_x(dy)$: 从 $x$ 出发的调和测度. 边界光滑且 Green 函数有边界正则性时 $\omega_x(dy)=K(x,y)dS_y$.<br><br>布朗运动: 设 $B_t$ 从 $x$ 出发, $\\tau$ 是首次出域时刻, 则 $u(x)=\\mathbb{E}_x[g(B_\\tau)]$: $\\Delta{}u=0$ 消去 Itô 公式的二阶项, $u(B_{t\\wedge\\tau})$ 成为有界鞅, 停在 $\\tau$ 即得边界数据的期望.<br><br>对应: 平均值性质 ↔ 各向同性无漂移的局部运动; 弱极值原理 ↔ 边界值的期望不超过边界最大值; Harnack ↔ 不同出发点的击中分布可比; 正则边界点 ↔ 附近出发的布朗运动高概率很快击中附近边界.<br><br>严格证明需要鞅停时理论."),

("pde::2",
 "热传导, 静电场, 复分析, 概率这四套语言里, $\\Gamma$, $G$, $K$ 各是什么? 二维为什么还有共形映射这条路?",
 "调和函数 $u$: 稳态温度场, 无电荷区电势, 解析函数的实部, 鞅.<br><br>$\\Gamma$: 点热源的稳态响应, 点电荷的自由空间电势 (二维对数势), 基本解.<br>$G$: 零边界温度下点源的响应, 接地导体内点电荷的电势, 带校正的点源.<br>$K$: 边界温度向内部的传播核, 边界电势的传播核, 布朗运动击中分布的密度.<br><br>二维特有的是共形映射: 单连通区域间共形映射保调和性; 若边界对应也良好, 圆盘 Poisson 公式就能翻译成一般区域的求解公式, 这与 Riemann 映射定理及其边界延拓理论相连.<br><br>这套对照的意义: 同一个公式在四门课里各叫一个名字, 认出它的物理身份比记住符号更有用."),

("pde::2",
 "弱解怎么定义? 它为什么是能量泛函的 Euler–Lagrange 方程? 存在性靠什么定理? 散度型方程与 Neumann 情形怎么摆?",
 "经典解 $\\Delta{}u=f$ 乘 $\\phi\\in{}C_c^\\infty$ 分部积分得 $\\int\\nabla{}u\\cdot\\nabla\\phi=-\\int{}f\\phi$; 右端只要 $f$ 可积, 左端只要 $\\nabla{}u$ 在合适意义下存在, 故以此式定义弱解, 零 Dirichlet 条件写成 $u\\in{}H_0^1$.<br><br>它又是 $J(v)=\\frac12\\int|\\nabla{}v|^2+\\int{}fv$ 的 Euler–Lagrange 方程: 解即能量极小元, 存在性由 Hilbert 空间中的 Riesz 表示或 Lax–Milgram 定理给出.<br><br>散度型 $-D_j(a_{ij}D_iu)=f$ 的弱形式 $\\int{}a_{ij}D_iuD_j\\phi=\\int{}f\\phi$, 一致椭圆条件保证双线性形式强制.<br><br>Neumann: 常数函数梯度为零, 唯一性只能在模去常数的空间里谈; 相容条件恰保证数据与常数测试函数配对时不矛盾.<br><br>路线差别: 变分法从能量与函数空间出发, Perron 从比较原理与上下解出发, 两条路都能造解, 但正则性论证完全不同."),

("pde::2",
 "解存在之后, 正则性有哪几个层次? 各以什么为假设与结论? Harnack 在其中出现在哪一层?",
 "四层.<br><br>一是经典内部正则性: $f\\in{}C^1$ 时 Newton 位势属 $C^2$ 且 $\\Delta{}u=f$; 更细的估计把 $f$ 减弱到局部 Hölder 连续.<br><br>二是 Schauder 理论: $f\\in{}C^{0,\\alpha}$ 时在适当条件下 $u\\in{}C^{2,\\alpha}$, 并有内部或全局先验估计; 可处理 Hölder 连续系数的一般椭圆方程.<br><br>三是 $L^p$ 理论: $f\\in{}L^p$ ($1<p<\\infty$) 时以弱导数形式得 $u\\in{}W^{2,p}_{loc}$, 关键工具是奇异积分算子的 $L^p$ 有界性.<br><br>四是散度型: 有界可测系数的一致椭圆散度型方程由 De Giorgi–Nash–Moser 理论得 Hölder 连续, 其中 Harnack 不等式是关键工具.<br><br>本章的三件工具各自对应一层: 平均值性质, Newton 位势的正则化 (正则核挖奇点), Harnack 收敛定理.<br><br>分清“存在解”与“解更光滑”是两个问题, 是读这一节的要点."),

("pde::2",
 "一致椭圆算子怎么定义? 本章五件工具在一般算子上各换成什么? 连续性方法做什么? Perron 方法真正依赖哪三件事?",
 "$L=a_{ij}D_{ij}+b_iD_i+c$, 若存在 $\\lambda>0$ 使 $a_{ij}\\xi_i\\xi_j\\ge\\lambda|\\xi|^2$, 则 $L$ 一致椭圆.<br><br>工具对应: 强, 弱极值原理 ↔ 椭圆比较原理 (唯一性与最大模); 内部导数估计 ↔ Schauder 与 $L^p$ 先验估计 (紧性与正则性); Harnack ↔ 一般散度型或非散度型 Harnack 估计 (非负解比较与收敛); Hopf 引理 ↔ 一致椭圆算子的边界点引理 (法向符号与强比较); Perron 上下解 ↔ 非线性方程的上, 下解与粘性解 (无显式公式时的存在性).<br><br>连续性方法: 把一般算子与 Laplace 算子连成一族 $L_t$, 用先验估计证明\"可解\"沿 $t$ 保持.<br><br>Perron 真正依赖三件事: 比较原理 (边界上不超过则内部保持, 给唯一性与一致上界); 局部改进 (候选在局部抬高而不出类, Laplace 用调和提升, 非线性用 bump); 极限稳定性 (上确界或极限仍保下解性质). 边界连续另需障碍函数或一对夹住数据的上下解.<br><br>研究新方程时的顺序: 有没有比较原理, 下解能否局部抬高, 极限是否稳定, 边界能否夹住."),

("pde::2",
 "粘性下解与上解怎么定义? 退化椭圆性为什么要求 $X\\ge{}Y$ 时 $F$ 更小? “从上方触摸”对应下解的方向为什么不能交换?",
 "$F(x,z,p,X)$ 连续且退化椭圆: $X\\ge{}Y$ (半正定差) 时 $F(x,z,p,X)\\le{}F(x,z,p,Y)$, 即 Hessian 越大 $F$ 越小; $F=-\\operatorname{tr}X$ 对应 $-\\Delta{}u=0$. 方程 $F(x,u,Du,D^2u)=0$.<br><br>$u\\in{}C(\\Omega)$ 是粘性下解: 任取 $x_0$ 与从上方触摸 $u$ 的 $\\phi\\in{}C^2$ ($\\phi\\ge{}u$, $\\phi(x_0)=u(x_0)$), 都有 $F(x_0,u,D\\phi(x_0),D^2\\phi(x_0))\\le0$. 上解则改用从下方触摸 ($\\psi\\le{}u$) 并要求 $\\ge0$; 两者兼有为粘性解.<br><br>方向不能交换: 从上方触摸给的是下解一侧的检验, 因为此时 $\phi$ 的 Hessian 不小于 $u$ 的\"应有\" Hessian, 配合 $F$ 随 Hessian 增大而减小才得到与 $\\Delta{}u\\ge0$ 一致的符号. $F=-\\Delta$ 时粘性下解正是 $\\Delta{}u\\ge0$ 的推广, 与下调和方向一致.<br><br>$u\\in{}C^2$ 时取 $\\phi=u$ 即恢复点态不等式; $u$ 不可微时微分转移到检验函数上, 没有消失.<br><br>比较原理不能自动得到: 对具体 $F$, 区域, 边界条件要单独证, 完全非线性时往往比存在性构造更难, 还需要比退化椭圆性更多的结构."),

("pde::2",
 "Ishii 构造怎么用照样 Perron 造粘性解? 三个步骤各消掉一个障碍? 它与第 2.9 节怎么一一对应?",
 "有界区域, $g\\in{}C(\\partial\\Omega)$, 比较原理成立, 有下解 $\\underline{}u$ 与上解 $\\overline{}u$ 在边界都连续趋于 $g$; 令 $S=\\{w:\\underline{}u\\le{}w\\le\\overline{}u$, $w$ 是粘性下解$\\}$, $W=\\sup_{w\\in{}S}w$.<br><br>其一, 上包络 $W^*$: 一族下解的上包络仍满足下解检验 (粘性解的稳定性).<br><br>其二, 下包络 $W_*$: 若某点不满足上解检验, 就用一个从下方触摸的光滑函数作局部抬升, 造出严格更大的下解, 与 $W$ 是上确界矛盾.<br><br>其三, 夹逼: 上下解在边界夹住 $g$, 对两个包络用比较原理得 $W^*\\le{}W_*$; 另一方面总有 $W_*\\le{}W^*$, 故相等, 得连续解, 边界值由夹逼取得.<br><br>与 2.9 的对应: 比较原理替最大值原理, bump 构造替调和提升, 粘性稳定性替 Harnack 收敛, 边界夹逼替障碍估计. Perron 没消去方程的困难, 只是把困难压到比较原理与边界估计两个可辨认的环节."),

("pde::2",
 "非凸扇形顶点为什么连续边值能取到而梯度发散? $\\beta=\\pi/\\alpha$ 与 $|\\nabla{}u|$ 的关系怎么算? 三个层次要分清什么?",
 "扇形 $\\Sigma_\\alpha$, 两侧直边 $u=0$, 分离变量 $u=r^\\beta{}w(\\theta)$ 得 $\\Delta{}u=r^{\\beta-2}(\\beta^2w+w'')=0$, 配 $w(0)=w(\\alpha)=0$ 得 $\\beta_k=k\\pi/\\alpha$, $w_k=\\sin(\\beta_k\\theta)$. 首模式 $u_\\alpha=r^{\\pi/\\alpha}\\sin(\\frac{\\pi\\theta}{\\alpha})$: 内调和, 两边为零, $r\\to0$ 连续趋于零.<br><br>$|\\nabla{}u_\\alpha|=\\frac{\\pi}{\\alpha}r^{\\pi/\\alpha-1}$ (径向与角向分量平方和恰好合并成这一项). 故: 凸角 $\\alpha<\\pi$ 时 $\\beta>1$, 梯度在顶点趋于零; 直边 $\\alpha=\\pi$ 时 $\\beta=1$, $u=x_2$ 无奇性; 非凸角 $\\alpha>\\pi$ 时 $0<\\beta<1$, $|\\nabla{}u|\\sim{}r^{\\beta-1}\\to\\infty$: 函数连续而梯度发散. 特例 $\\alpha=3\\pi/2$ 给 $\\beta=2/3$, $\\alpha=2\\pi$ (裂缝) 给 $\\beta=1/2$, 即反平面裂缝的 $r^{-1/2}$ 尺度; 二阶导数按 $r^{\\beta-2}$ 变化, 更不能指望 $C^2$ 到顶点.<br><br>三个层次: 边界正则性上这些顶点仍是正则点, 连续边值能连续取到, 外球条件失败不等于解不存在 (更强结论见 ch05 定理 5.1.2); 函数正则性上首模式只有有限 Hölder 正则性; 导数奇异性上 $\\beta<1$ 时梯度无界, 这是局部几何的限制, 不是算错.<br><br>推论: 数值格式若按光滑解估误差会掉收敛阶, 对策是角点加密, 在有限元空间里加 $r^\\beta\\sin(\\beta\\theta)$ 奇异函数, 把解拆成光滑部分加有限个角模式."),

("pde::2",
 "五点差分格式为什么是离散平均值性质? 它带来什么? Jacobi 迭代与调和提升是什么关系? 本章常用符号与三个典型核要记住什么?",
 "五点格式 $\\frac{u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}-4u_{i,j}}{h^2}$ 逼近 $\\Delta{}u$, 离散 Laplace 方程等价于 $u_{i,j}=\\frac14(u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1})$: 中心值等于四邻平均, 即离散平均值性质.<br><br>由此可证离散强弱极值原理, 得唯一性与稳定性; Jacobi 迭代反复做这个替换, 就是离散的调和提升, 与 Perron 都靠局部平均造逼近, 但收敛证明不同.<br><br>符号约定: $\\Delta{}u=f$, $-\\Delta\\Gamma=\\delta_0$, $Nf=-\\Gamma*f$, $G=\\Gamma+\\Phi$ 且 $\\Phi=-\\Gamma$ 于边界, $u(x)=-\\int{}Gf-\\int{}gD_{\\nu}G$; 改用 $-\\Delta{}u=f$ 必须同步改 Newton 位势与 Green 公式的符号, 不能只换右端.<br><br>三个典型核 (统一 $K=-D_{\\nu}G$): 半空间 $\\frac{2x_n}{\\omega_n|x-y|^n}$; 整球 $\\frac{R^2-|x|^2}{\\omega_nR|x-y|^n}$; 半球的球面 $K_R(x,y)-K_R(x^-,y)$ 与平底 $\\frac{2x_n}{\\omega_n}(\\frac{1}{|x-y|^n}-\\frac{R^n}{|x|^n|y-x^*|^n})$. 二维圆盘的 Poisson 积分等价于带 $(r/R)^k$ 权的 Fourier 级数.<br><br>读后续材料的顺序: 先重算本章显式例, 再 Sobolev 与弱解 (Lax–Milgram), 然后 Hölder 空间与 Schauder, 再一般椭圆的比较原理与连续性方法, 最后粘性解与完全非线性."),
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

