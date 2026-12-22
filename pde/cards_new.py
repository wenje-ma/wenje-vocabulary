# -*- coding: utf-8 -*-
# 偏微分方程大卡: 以四份习题 md 156 题为外圈反查 PPT, 只保留习题引用或同型的方法簇.
# 三元组 (tag, front, back). 公式一律行内 $...$, 分段 <br><br>, 列表 "- ".
# 已剔除: C-K 定理, 一阶拟线性特征线, Perron 方法, 角点障碍, 分布论, 量子势阱, n 维 FT.

CARDS = [
# ==================== pde::1 基础 ====================
(
"pde::1",
"三类典型方程各自怎么来, 配哪些定解条件? 三类边界条件是什么? 二阶方程如何按二次型分椭圆, 抛物, 双曲?",
r"典型方程: 热传导 $u_t-a^2u_{xx}=0$ 属抛物, 时间一阶, 配初值加边界; 弦振动 $u_{tt}-a^2u_{xx}=0$ 属双曲, 时间二阶, 配初位移加初速度加边界; Laplace 与 Poisson $\Delta u=0$, $-\Delta u=f$ 属椭圆, 定常, 只配边界.<br><br>"
r"三类边界条件: Dirichlet 给 $u$; Neumann 给法向导数 $D_\nu u$; Robin 给 $\alpha u+D_\nu u$.<br><br>"
r"二阶分类: 方程 $a_{11}u_{xx}+2a_{12}u_{xy}+a_{22}u_{yy}+\cdots=0$, 判据 $\Delta=a_{12}^2-a_{11}a_{22}$. $\Delta&gt;0$ 双曲, 两族实特征线; $\Delta&lt;0$ 椭圆, 无实特征线; $\Delta=0$ 抛物, 一族特征线. 特征方程 $a_{11}(dy)^2-2a_{12}dx\,dy+a_{22}(dx)^2=0$.<br><br>"
r"古典解要求各阶偏导连续到方程; 广义解在弱意义下满足方程."
),

# ==================== pde::2 位势 ====================
(
"pde::2",
"怎样判别一个函数调和? 极, 球, 柱坐标下 Laplace 算子怎么写? 怎样用平均值性质算原点值或曲面积分?",
r"调和定义: $\Delta u=0$ 于 $\Omega$. 判别可直接算二阶导数之和, 也可取复解析函数的实部或虚部, 如 $e^x\cos y$, $e^x\sin y$, $x^2-y^2$, $2xy$.<br><br>"
r"坐标算子: 二维极坐标 $(r,\theta)$ 为 $\Delta u=u_{rr}+\frac1r u_r+\frac1{r^2}u_{\theta\theta}$; 三维球坐标 $(r,\theta,\phi)$ 为 $\Delta u=u_{rr}+\frac2r u_r+\frac1{r^2\sin\theta}\partial_\theta(\sin\theta\,u_\theta)+\frac1{r^2\sin^2\theta}u_{\phi\phi}$; 三维柱坐标 $(r,\theta,z)$ 为 $\Delta u=u_{rr}+\frac1r u_r+\frac1{r^2}u_{\theta\theta}+u_{zz}$.<br><br>"
r"极坐标调和基本解: 二维 $\ln r$; $r^n\cos n\theta$, $r^n\sin n\theta$ ($n$ 为整数). 二次调和多项式是次数不超过 $2$ 且 $\Delta P=0$ 的多项式, $x_ix_j$ ($i\ne j$) 与 $x_i^2-\frac1n|x|^2$ 型.<br><br>"
r"球面平均值性质: $u(x)=\frac1{\omega_nR^{n-1}}\int_{\partial B_R(x)}u\,dS$, 故原点值等于球面平均.<br><br>"
r"用面积分判调和: 若对任意球面 $S$ 有 $\int_S D_\nu u\,dS=0$, 由 Gauss 公式 $\int_S D_\nu u=\int_B\Delta u$ 得 $\Delta u=0$. 分布意义下, 若对任意 $\varphi\in C^2_0(\Omega)$ 有 $\int_\Omega u\Delta\varphi=0$, 则 $u$ 调和."
),
(
"pde::2",
r"次调和怎么定义, 有哪些判别与不等式? 奇延拓, Kelvin 变换, 球平均与 $\Delta$ 如何交换?",
r"次调和 (下调和): $\Delta u\ge0$, 即 $-\Delta u\le0$. 判别: 光滑凸函数复合调和函数仍次调和; 调和函数的 $|\nabla u|^2$ 次调和.<br><br>"
r"次调和均值不等式: $u(x)\le\frac1{\omega_nR^{n-1}}\int_{\partial B_R(x)}u\,dS$; Poisson 型上界 $u(x)\le\frac{r^2-|x|^2}{\omega_nr}\int_{\partial B_r}\frac{u(\xi)}{|x-\xi|^n}dS_\xi$.<br><br>"
r"球体积分递增: 次调和时 $\frac1{r^n}\int_{|x|\le r}u\,dx\le\frac1{R^n}\int_{|x|\le R}u\,dx$.<br><br>"
r"奇延拓: 上半球平底上 $u=0$, 奇延拓到下半球后全球调和, 边界值正负抵消, 平均值性质成立.<br><br>"
r"Kelvin 变换: $x^*=x/|x|^2$, $K[u](x^*)=|x|^{n-2}u(x)$; $u$ 调和当且仅当 $K[u]$ 在反演区域调和.<br><br>"
r"球平均可交换: $u_r(x)=\frac1{\omega_nr^{n-1}}\int_{\partial B_r(x)}u\,dS$, 则 $\Delta u_r=(\Delta u)_r$."
),
(
"pde::2",
"调和函数的点估计, 梯度估计怎么给? 全空间可积或增长条件下 Liouville 怎么推广? Harnack 与收敛性结论是什么?",
r"点估计: $|u|^2$ 次调和, 由 $L^2$ 积分 $M=\int_{B_R}u^2$ 用均值不等式估 $|u(0)|$ 与 $|u(x)|$, 距离取 $R-|x|$.<br><br>"
r"全空间可积性: 不恒为零的调和函数 $\int_{\mathbb R^n}u^2$ 发散; 若 $\int_{\mathbb R^n}|u|^p&lt;\infty$ ($p&gt;0$) 则 $u\equiv0$.<br><br>"
r"梯度估计: 单位球内有界调和函数满足 $\sup_{B_1}(1-|x|)|\nabla u|&lt;\infty$.<br><br>"
r"Liouville 推广: 全空间调和且 $|u(x)|\le C_1|x|^m+C_2$ ($m$ 非负整数) 则 $u$ 是次数不超过 $m$ 的调和多项式; 有界调和为常数.<br><br>"
r"Harnack 振荡衰减: 对非负调和函数, $\omega(R)=\sup_{B_R}u-\inf_{B_R}u$ 满足 $\omega(R/2)\le\eta\,\omega(R)$; 若 $\sup_{B_{R_0}}|u|\le M_0$, 则 $\omega(R)\le C(M_0+1)(R/R_0)^\alpha$.<br><br>"
r"收敛: 调和列在边界一致收敛则在内部一致收敛, 极限仍调和, 用内部估计加平均值性质."
),
(
"pde::2",
"弱极值原理怎么用? 比较原理, 带零阶项或 Robin 边界的估计与唯一性怎么证? 常用积分恒等式是什么?",
r"弱极值原理: 调和函数的最大, 最小值都在边界取得; $-\Delta u=f$ 同理由辅助函数证.<br><br>"
r"比较原理: $-\Delta u\ge-\Delta v$ 且 $u\le v$ 于边界则 $u\le v$ 于区域.<br><br>"
r"典型估计: $-\Delta u=1$, $u=0$ 边界时 $\frac1{2n}\min_{\partial\Omega}|x-x_0|^2\le u(x_0)\le\frac1{2n}\max_{\partial\Omega}|x-x_0|^2$; $-\Delta u+c(x)u=f$, $c\ge c_0&gt;0$, $u=0$ 时 $\max|u|\le\frac1{c_0}\sup|f|$; 边界 $|\phi|\le1$ 且方程 $\Delta u=u^3-u$ 时 $\max|u|\le1$; $-\Delta u=f(u)$, $f(t)=0$ 当 $t\le0$, $u=0$ 时 $u\ge0$; Robin 边界 $D_\nu u+\alpha u=\phi$, $\alpha\ge\alpha_0&gt;0$ 时 $\max|u|\le\frac1{\alpha_0}\max_{\partial\Omega}|\phi|$.<br><br>"
r"Robin 唯一性: 齐次问题解 $u$, 用第一 Green 公式 $\int_\Omega|\nabla u|^2+\int_{\partial\Omega}\sigma u^2=\int_\Omega u\Delta u$, $\sigma&gt;0$ 推出 $u\equiv0$.<br><br>"
r"积分恒等式: 矩形上 $u=0$ 于 $y=0,1$ 时 $\frac{d^2}{dx^2}\int_0^1u^2dy=2\int_0^1(u_x^2+u_y^2)dy$."
),
(
"pde::2",
"基本解长什么样? Newton 位势的远场展开, 矩零衰减与全空间唯一性怎么推?",
r"基本解 ($\Delta\Gamma=-\delta_0$): $n\ge3$ 时 $\Gamma(x)=\frac1{(n-2)\omega_n}|x|^{2-n}$; $n=2$ 时 $\Gamma(x)=-\frac1{2\pi}\ln|x|$.<br><br>"
r"Newton 位势: $u_0(x)=-\int_\Omega\Gamma(x-y)f(y)dy$, 满足 $-\Delta u_0=f$.<br><br>"
r"远场展开: $f\in C^2_c$, $M=\int f$, $|x|\to\infty$ 时 $u_0(x)=-\frac{M}{(n-2)\omega_n}|x|^{2-n}+O(|x|^{1-n})$.<br><br>"
r"矩零衰减: $M=0$ 时 $u_0=O(|x|^{1-n})$; 若一阶矩 $m_i=\int y_if=0$ 同时成立, 则 $u_0=O(|x|^{-n})$.<br><br>"
r"全空间唯一性: $v$ 满足 $\Delta v=f$ 且 $v(x)\to0$ ($|x|\to\infty$) 则 $v=u_0$.<br><br>"
r"全空间特解: 对给定右端 $f$ 凑多项式或高斯型特解, 再按无穷远条件定常数."
),
(
"pde::2",
"Green 函数怎么定义, 有何性质? 半空间, 球, 象限, 半球镜像法怎么构造? Poisson 公式与核? 边界奇点与可去性?",
r"Green 函数: $G(x,y)=\Gamma(x-y)+\Phi(x,y)$, $\Phi$ 调和, 边界上 $\Phi=-\Gamma$; $G$ 在 $\Omega\setminus\{x\}$ 调和, 边界为零. 唯一, 对称 $G(x,y)=G(y,x)$, 严格正.<br><br>"
r"Poisson 核 $K=-D_\nu G$: $K\ge0$, $\int_{\partial\Omega}K\,dS=1$; $f=0$ 时 $u(x)=\int_{\partial\Omega}K(x,y)g(y)dS_y$.<br><br>"
r"半空间 $\mathbb R^n_+$: 反射 $x^*=(x',-x_n)$, $G=\Gamma(x-y)-\Gamma(x^*-y)$, 核 $K=\frac{2x_n}{\omega_n|x-y|^n}$.<br><br>"
r"球 $B_R$: 反演 $x^*=R^2x/|x|^2$, $G=\Gamma(x-y)-\Gamma(a(y-x^*))$ ($a=|x|/R$), 核 $K_R=\frac{R^2-|x|^2}{\omega_nR|x-y|^n}$; 球 Poisson 积分 $u=\frac{R^2-|x|^2}{\omega_nR}\int_{\partial B_R}g(y)/|x-y|^n dS$. 二维圆盘核 $K=\frac{R^2-r^2}{2\pi(R^2+r^2-2Rr\cos(\theta-\phi))}$.<br><br>"
r"象限与四分之一圆: 三个镜像点组合, 两反射一中心反演, 符号由边界相消决定; 半球 $G_D=G_R(x,y)-G_R(x^-,y)$ 为 Dirichlet, $G_{\rm mix}=G_R+G_R(x^-,y)$ 平底为 Neumann.<br><br>"
r"多项式边值: $g=P$ 时先凑调和多项式, 用 $\Delta P$ 配 $(R^2-|x|^2)$ 修正项, $\Delta P$ 为常数或一次时系数不同.<br><br>"
r"Green 位势 $w(x)=\int_\Omega G(x,y)dy$ 满足 $-\Delta w=1$, $w=0$; 比较估计 $|U(x)|\le w(x)\sup|f|$.<br><br>"
r"边界奇点: 除 $x_0$ 外 $u=g$, $x_0$ 附近 $|u|\le M_0$ 时 $\sup_\Omega|u|\le\max\{M_0,\sup_{\partial\Omega\setminus\{x_0\}}|g|\}$; 有界解在 $n\ge3$ 与 $n=2$ 均唯一.<br><br>"
r"可去奇点: $u$ 在穿孔球内调和且 $u=o(\Gamma)$ 则可调和延拓, 有界孤立奇点必可去; 低维奇点集 ($n-2$ 维超平面, 一维线段) 上的有界解同样可去."
),
(
"pde::2",
"Neumann 问题相容性条件是什么, 解相差什么? 外问题唯一性与维数差异? 圆, 环, 半圆分离变量解?",
r"Neumann 相容性: $\int_{\partial\Omega}D_\nu u\,dS=\int_\Omega\Delta u\,dx$; 相容性不满足则无解; 有解时解相差一个常数.<br><br>"
r"外问题基本积分公式: 外部调和且 $|u|\le C/|x|$, $|u_{x_i}|\le C/|x|^2$ 时, 外区域上表示公式成立.<br><br>"
r"外问题唯一性: $n=2$ 有界解唯一; $n\ge3$ 要求 $u(x)\to0$ 才唯一. 二维用对数比较函数 $v_R=M\log(|y|/r_0)/\log(R/r_0)$, 三维与高维用无穷远衰减加极值原理.<br><br>"
r"反演变换外部边值: 圆外有界调和 $u(\rho,\theta)$, 令 $v(r,\theta)=u(R^2/r,\theta)$ 化为圆内调和问题.<br><br>"
r"二维外问题存在唯一: 区域满足内圆条件, 边值连续时, 有界外 Dirichlet 问题存在唯一解.<br><br>"
r"维数差异: $n=2$ 有界即可排除非零齐次解; $n\ge3$ 不附无穷远衰减则不唯一, 球外 $1-R/|x|$ 型有界但不趋于零.<br><br>"
r"分离变量: 圆内 $u=A_0+\sum r^n(A_n\cos n\theta+B_n\sin n\theta)$; 环域径向通解含 $\ln r$ 与 $r^{\pm n}$; 半圆直边 $u=0$ 取 $\sin(n\theta)$, Neumann 直边取 $\cos(n\theta)$. Poisson 方程先凑特解再解齐次边值."
),

# ==================== pde::3 热传导 ====================
(
"pde::3",
"齐次方程齐次边界怎么分离变量? 各类边界特征值与特征函数是什么? SL 问题性质与几何区域展开?",
r"步骤: 设 $u=X(x)T(t)$, 代入 $u_t-a^2u_{xx}=0$ 得 $X''+\lambda X=0$, $T'+a^2\lambda T=0$; 解特征值问题定 $\lambda_n$, $X_n$, 再 $T_n=e^{-a^2\lambda_nt}$.<br><br>"
r"一维边界特征函数: 两端 Dirichlet $X_n=\sin(n\pi x/l)$, $\lambda_n=(n\pi/l)^2$; 两端 Neumann $X_0=1$, $X_n=\cos(n\pi x/l)$; 混合 $X'(0)=0$, $X(l)=0$ 取 $X_n=\cos((n+1/2)\pi x/l)$; Robin $X'(0)-\sigma X(0)=X'(l)+\sigma X(l)=0$ 的 $\mu$ 由超越方程定, 特征函数 $\cos\mu x$ 型; 周期边界取 $e^{ikx}$, 每个非零 $\lambda$ 对应两个实特征函数.<br><br>"
r"SL 性质: $(kX')'+\lambda\rho X=0$, $k\ge k_0&gt;0$, $\rho\ge\rho_0&gt;0$; 特征值非负, 两侧不全 Neumann 时为正; 不同特征函数带权 $\rho$ 正交; 特征值单调增至无穷, 特征函数系完备.<br><br>"
r"化简: 变系数 $u''+2u'+\lambda u=0$ 令 $u=e^{-x}v$; Euler 方程 $x^2u''+3xu'+\lambda u=0$ 令 $x=e^t$.<br><br>"
r"几何区域: 圆内与半圆对 $\theta$ 正弦或余弦展开; 矩形四边齐次按 $x,y$ 双重展开; 圆环径向含 $\ln r$, $r^{\pm n}$; 扇形按角度本征函数; 扇环叠加 $u=u_1+u_2$, 径向换 $r=e^s$."
),
(
"pde::3",
"非齐次项怎么特征展开? 非齐次边界怎么齐次化? 长时稳态极限? 级数解古典性与相容条件?",
r"Duhamel 原理: $w(x,t;\tau)$ 是齐次问题以 $f(x,\tau)$ 为初值的解, 则 $u(x,t)=\int_0^t w(x,t-\tau;\tau)d\tau$ 满足 $u_t-a^2u_{xx}=f$, $u(x,0)=0$.<br><br>"
r"特征展开: $f=\sum f_n(t)X_n$, $\varphi=\sum\varphi_nX_n$, $T_n(t)=e^{-a^2\lambda_nt}\varphi_n+\int_0^t e^{-a^2\lambda_n(t-\tau)}f_n(\tau)d\tau$.<br><br>"
r"阻尼项 $u_t-a^2u_{xx}-b^2u=0$: 令 $u=e^{-b^2t}v$ 化为标准问题, 时间因子 $e^{-(a^2\lambda_n+b^2)t}$.<br><br>"
r"边界齐次化: 找辅助函数 $w(x,t)$ 承担非齐边界, 线性或稳态 $v(x)$, 令 $u=w+v$, 使 $v$ 边界为零再分离变量; 稳态 $-a^2v''+b(v-u_0)=0$ 解出后令 $u=v+w$.<br><br>"
r"长时行为: 齐次齐边界解随 $e^{-a^2\lambda_1t}\to0$; 稳态边界 $U_1,U_2$ 时 $u(x,t)\to(1-x/l)U_1+(x/l)U_2$; 含 $h(u-U_0)$ 项趋于 $U_0$.<br><br>"
r"圆域 Neumann 长时行为: 相容性 $\int_0^{2\pi}f=0$ 才有解, 解差一常数; 级数 $u=C+\sum r^n/(nr_0^{n-1})(a_n\cos n\theta+b_n\sin n\theta)$.<br><br>"
r"扇形与半圆: 直边齐次取相应正弦或余弦; 直边非齐次时叠加 $u=v+w$, $v$ 承担直边数据, $w$ 在直边为零, 圆弧补偿差值.<br><br>"
r"古典性: $\varphi\in C^1$ 且端点相容 $\varphi(0)=\varphi(l)=0$ 时, $t&gt;0$ 闭子区域上级数可逐项求导; 不相容, 如 $\varphi\equiv1$, 时形式解不能连续到初值边界."
),
(
"pde::3",
"FT 定义, 性质与常用变换对? 怎样用 FT 解热方程初值问题与含势方程? 自相似解与半无界延拓?",
r"定义: $\hat f(\xi)=\int_{\mathbb R}f(x)e^{-i\xi x}dx$, 逆变换 $f(x)=\frac1{2\pi}\int\hat f(\xi)e^{i\xi x}d\xi$; $n$ 维用 $e^{-i\langle\xi,x\rangle}$, 逆变换因子 $(2\pi)^{-n}$.<br><br>"
r"性质: 线性; 平移 $\mathcal F[f(x-a)]=e^{-i\xi a}\hat f$, 调幅 $\mathcal F[f(x)e^{iax}]=\hat f(\xi-a)$; 微分 $\mathcal F[f']=i\xi\hat f$, $\mathcal F[xf]=i\partial_\xi\hat f$; 积分 $\mathcal F[\int_{-\infty}^xf]=\hat f/(i\xi)$; 卷积 $\mathcal F[f*g]=\hat f\hat g$, $\mathcal F[fg]=(2\pi)^{-1}\hat f*\hat g$; Parseval $\int|f|^2=\frac1{2\pi}\int|\hat f|^2$.<br><br>"
r"常用变换对: 矩形 $1_{[-a,a]}\mapsto2\sin(a\xi)/\xi$; $e^{-a|x|}\mapsto2a/(a^2+\xi^2)$; $e^{-Ax^2}\mapsto\sqrt{\pi/A}\,e^{-\xi^2/(4A)}$; $e^{-x^2/2}\mapsto\sqrt{2\pi}e^{-\xi^2/2}$; $1/(a^2+x^2)\mapsto\pi/a\,e^{-a|\xi|}$; 二次相位 $\cos kx^2$, $\sin kx^2$ 按 Fresnel 积分给.<br><br>"
r"热核: $K(x,t)=\frac1{2a\sqrt{\pi t}}e^{-x^2/(4a^2t)}$; Poisson 公式 $u=\varphi*K=\frac1{2a\sqrt{\pi t}}\int\varphi(z)e^{-(x-z)^2/(4a^2t)}dz$. 非齐次 $\hat u=\hat\varphi e^{-a^2\xi^2t}+\int_0^t\hat f(\xi,\tau)e^{-a^2\xi^2(t-\tau)}d\tau$.<br><br>"
r"含势与变系数: FT 后 $u$ 项变 $i\hat u_\xi$, 化成常微分方程解 $\hat u$ 再逆变换; 含 $tu$ 项用变换 $w=e^{-t^2}u$ 消去.<br><br>"
r"多项式与三角初值: $x^2$, $1$, $x+x^2$, $\sin x$, $\cos x$ 直接代入热核卷积, 高斯矩; 阶梯与分段初值用误差函数 $\Phi(z)=\frac2{\sqrt\pi}\int_0^ze^{-\xi^2}d\xi$ 表出.<br><br>"
r"自相似解: $u=t^{-1/2}f(x/(2a\sqrt t))$ 化为 $f$ 的常微分方程; 相似变换 $u(kx+\alpha,k^2t+\beta)$ 与对偶变换保持方程.<br><br>"
r"半无界延拓: Dirichlet 边界 $u(0,t)=g$ 先减 $g(t)$ 再奇延拓; Neumann 偶延拓; Robin 延拓使 $\varphi'-\sigma\varphi$ 为奇函数; 再用 Poisson 公式. 核逼近 $\delta$: 初值 $1/h\,1_{|x|\le h}$ 的解在 $h\to0$ 时趋于热核."
),
(
"pde::3",
"热方程弱极值原理与比较原理怎么证? 带零阶项, 下解, 梯度项的估计与唯一性? 增长条件零解?",
r"弱极值原理: $u_t-a^2u_{xx}\le0$ 时 $\max_{\overline Q_T}u=\max_{\partial_pQ_T}u$, 抛物边界为侧边加底边; 严格不等式用反证, 一般情形加 $u_\varepsilon=u+\varepsilon t$ 令 $\varepsilon\to0$.<br><br>"
r"比较原理: $u_t-a^2u_{xx}+cu\le0$, $c\ge0$ 且 $u|_{\partial_p}\le0$ 则 $u\le0$, 辅助 $v=u+\varepsilon e^{\alpha x}$ 取 $\alpha$ 充分大.<br><br>"
r"最大模估计: Cauchy 解 $|u(x,t)|\le\frac1{2a\sqrt{\pi t}}\int|\varphi|$; 带 $-cu$ 项 $|u|\le e^{ct}\max\{\max|\varphi|,\max|\mu_1|,\max|\mu_2|\}$.<br><br>"
r"非负解估计: $u_t-u_{xx}=u$, $u|_\Gamma\le M$ 则 $u\le Me^t$.<br><br>"
r"下解: $v_t-a^2\Delta v\le0$ 满足 $\max v=\max_{\partial_p}v$; 凸函数复合热方程解仍是下解; $a^2|Du|^2+u_t^2$ 是下解.<br><br>"
r"含梯度项比较: $Lu=u_t-u_{xx}+|u_x|$, $Lu\le Lv$ 且 $u\le v$ 于抛物边界则 $u\le v$.<br><br>"
r"增长条件零解: 初值为零的古典解, 若 $\lim_{l\to\infty}M_l/l^2=0$ ($M_l=\sup_{|x|\le l,0\le t\le T}|u|$) 则 $u\equiv0$.<br><br>"
r"唯一性稳定性: 第一初边值问题解唯一, 并在最大模意义下连续依赖初值与边界数据."
),
(
"pde::3",
"$L^2$ 能量估计怎么乘 $u$ 推? 能量衰减到零与指数估计? 梯度估计, 区间长度与边值参数单调性?",
r"$L^2$ 能量估计: 方程乘 $u$ 积分, 分部积分得 $\sup_t\int u_x^2+\int\int u_t^2\le M(\int\varphi'^2+\int\int f^2)$; Robin 边界情形 $\sup_t\int u^2+\int\int u_x^2\le M(\int\varphi^2+\int\int f^2)$, $M$ 只依赖 $T,a$.<br><br>"
r"能量单调性: $E(t)=\frac12\int_\Omega u^2$, $E'(t)\le0$; $\|u(\cdot,t)\|_{L^2}\le\|\varphi\|_{L^2}$; 齐次问题解唯一. $a$ 有界不必非负时唯一性仍需讨论反例.<br><br>"
r"能量衰减到零: 齐次齐边界时 $\int_0^lu^2dx\to0$ ($t\to\infty$).<br><br>"
r"指数衰减: $E(t)=\int u^2$, $E'(t)=-2a^2\int u_x^2\le0$; 由 $\int u^2\le(l/\pi)^2\int u_x^2$ 得 $E(t)\le e^{-2a^2\lambda_1t}E(0)$, $\lambda_1=(\pi/l)^2$, 最优, $\varphi=\sin\pi x/l$ 取等. Neumann 时均值 $\bar u$ 守恒, 偏差按同式衰减, $u\to\bar\varphi$ ($L^2$).<br><br>"
r"梯度估计: Dirichlet 边界端点梯度 $|u_x(0,t)|$, $|u_x(l,t)|$ 与内部 $|u_x|$ 可由 $\|\varphi\|_{C^1}$ 控制; Robin 边界情形同样给出 $\max|u_x|$ 估计.<br><br>"
r"单调性: 解关于区间长度 $l$ 单调递减, $l_1&lt;l_2$ 时 $u_{l_1}\ge u_{l_2}$; Robin 参数 $h$ 增大时 $u_h$ 单调递增, $0\le u\le u_0$."
),

# ==================== pde::4 波动 ====================
(
"pde::4",
"波动方程分离变量解与时间因子? 零特征值模态, 阻尼, 非齐次强迫与共振? 边界齐次化辅助函数?",
r"分离变量: $X''+\lambda X=0$, 时间方程 $T''+a^2\lambda T=0$; $T_n=A_n\cos(a\sqrt{\lambda_n}t)+B_n\sin(a\sqrt{\lambda_n}t)$, $B_n=\psi_n/(a\sqrt{\lambda_n})$.<br><br>"
r"两端 Dirichlet: $X_n=\sin(n\pi x/l)$, 频率 $\omega_n=an\pi/l$; 驻波 $u=\sum(A_n\cos\omega_nt+B_n\sin\omega_nt)\sin(n\pi x/l)$. 基音 $\omega_1=\pi a/l$, 泛音倍频.<br><br>"
r"两端 Neumann: 零特征值对应常数模态 $T_0=A_0+B_0t$; 其余 $\cos(n\pi x/l)$.<br><br>"
r"混合与 Robin 边界: $X'(0)=0$, $X(l)=0$ 取 $\cos((n+1/2)\pi x/l)$; Robin 由超越方程定频率.<br><br>"
r"阻尼 $u_{tt}-u_{xx}+u_t=0$: 时间模态阻尼振动, $t\to\infty$ 一致指数衰减到零.<br><br>"
r"非齐次与强迫: 特征展开 $T_n''+\omega_n^2T_n=f_n(t)$; 共振当强迫频率等于某阶 $\omega_n$, 对应模态振幅随 $t$ 线性增长; 非共振有稳态振幅.<br><br>"
r"边界齐次化: 按 $\alpha,\beta$ 是否为零构造辅助函数承担非齐边界, Robin 用线性函数, Neumann 端用斜函数, 令 $u=w+v$ 后 $v$ 齐次."
),
(
"pde::4",
"通解与 d'Alembert 公式? 依赖, 影响, 决定区域? 非齐次 Duhamel, Goursat, 半无界奇/偶延拓与相容条件?",
r"通解: $u=F(x+at)+G(x-at)$, 左行波沿 $dx/dt=-a$, 右行波沿 $dx/dt=a$.<br><br>"
r"d'Alembert: $u=\frac12[\phi(x-at)+\phi(x+at)]+\frac1{2a}\int_{x-at}^{x+at}\psi(\zeta)d\zeta$.<br><br>"
r"区域: 依赖区域 $[x_0-at_0,x_0+at_0]$; 影响区域 $|x-x_0|\le at$; 决定区域 $x_1+at\le x\le x_2-at$; 特征三角形 $|x-x_0|\le a(t_0-t)$.<br><br>"
r"非齐次: Duhamel 把 $f(\xi,\tau)$ 当瞬时初速度, $u=\frac1{2a}\int_0^t\int_{x-a(t-\tau)}^{x+a(t-\tau)}f(\xi,\tau)d\xi d\tau$.<br><br>"
r"Goursat 与 Darboux: 两特征线 $x=\pm at$ 上给数据, $\phi(0)=\psi(0)$ 接头; 行波系数由两条线数据解出.<br><br>"
r"半无界: Dirichlet 边界 $u(0,t)=g$ 奇延拓初值; Neumann 偶延拓; 延拓后用 d'Alembert 公式. 奇偶性保持, 初值不光滑性沿特征线传播不衰减.<br><br>"
r"角点相容: 经典解要求 $\phi(0)=\psi(0)=0$ 及更高阶端点相容; Robin 半无界要求 $\phi'_+(0)+b\phi(0+)=0$, $\psi'_+(0)+b\psi(0+)=0$.<br><br>"
r"指数变换消阻尼: $u_{tt}-a^2u_{xx}+2ku_t+k^2u=0$ 经指数变换化为标准波动方程."
),
(
"pde::4",
"三维 Kirchhoff 公式? 二维降维 Poisson 公式? 球对称解与球面平均 EPD 方程? 衰减阶与前后阵面?",
r"三维 Kirchhoff: $u=\frac1{4\pi(at)^2}\int_{\partial B_{at}(x)}[\phi(y)+(y-x)\cdot\nabla\phi(y)+t\psi(y)]dS_y$. 只依赖球面数据, 无后效.<br><br>"
r"正则性: $\phi\in C^3$, $\psi\in C^2$ 时 $u\in C^2$; 紧支初值 $|u|\le Ct^{-1}$.<br><br>"
r"推迟势: 非齐次 $u=\frac1{4\pi a^2}\int_{B_{at}(x)}f(y,t-|y-x|/a)/|y-x|dy$.<br><br>"
r"二维 Poisson 降维: $u=\frac1{2\pi a}(\partial_t\int_{B_{at}(x)}\phi/\sqrt{(at)^2-|y-x|^2}dy+\int_{B_{at}(x)}\psi/\sqrt{(at)^2-|y-x|^2}dy)$; 积分域圆盘, 留尾波.<br><br>"
r"球对称: $u=u(r,t)$, $v=ru$ 满足一维波动; 球面平均 $M$ 满足 Euler–Poisson–Darboux 方程 $M_{tt}=a^2(M_{rr}+\frac{n-1}{r}M_r)$.<br><br>"
r"依赖区域: 三维只依赖球面 $\partial B_{at}(x)$; 二维依赖圆盘 $B_{at}(x)$, 柱面波.<br><br>"
r"衰减: 三维紧支 $t^{-1}$; 二维紧支 $t^{-1/2}$ 一致趋于零.<br><br>"
r"Huygens: 三维前后阵面清晰, 过境归零; 二维一般只有前阵面并出现拖尾."
),
(
"pde::4",
"总能量与能量不等式? 守恒, 阻尼, 耗散边界? 唯一性稳定性与局部能量估计?",
r"总能量: $E(t)=\frac12\int_\Omega(u_t^2+a^2|\nabla u|^2)dx$. 齐次齐边界 $E'(t)=0$ 守恒.<br><br>"
r"能量不等式: $E(t)\le E(0)+C\int_0^t\int_\Omega f^2$; 差解齐次, 初值零给 $E(t)\equiv0$, 故唯一; 代入初值 $L^2$ 模得连续依赖, 稳定性.<br><br>"
r"第三边值: 能量多一边界势能 $\frac{a^2\sigma}{2}\int_{\partial\Omega}u^2dS$, $\sigma&gt;0$ 时守恒并控制解.<br><br>"
r"阻尼 $u_{tt}-a^2\Delta u+\alpha u_t=0$: $E'(t)=-\alpha\int u_t^2\le0$, 能量单调不增; 变系数弦 $\rho u_{tt}-(ku_x)_x+u_t+qu=0$ 同样建能量递减.<br><br>"
r"耗散边界: $u_x(1,t)+u_t(1,t)=0$ 吃掉边界能量, 能量单调下降; 存在 $T&gt;0$ 后 $u\equiv0$.<br><br>"
r"局部能量: 一维 $[x_1,x_2]$ 上 $\int_{x_1}^{x_2}(u_t^2+a^2u_x^2)dx\le\int_{x_1-at}^{x_2+at}(\psi^2+a^2\phi'^2)dx$, 体现有限传播速度; $n$ 维在收缩球 $\Omega_t=\{|x|&lt;R-a(T-t)\}$ 上建局部能量, 移动边界项符号保证估计.<br><br>"
r"大时间能量: $k(t)=\frac12\int u_t^2$, $p(t)=\frac12\int u_x^2$, $e=k+p$ 守恒; $t$ 充分大时 $k=p=e/2$.<br><br>"
r"非线性势能: $u_{tt}-\Delta u+u^3=0$ 能量含四次势能 $\frac14\int u^4$; 零初值由能量守恒推出 $u\equiv0$."
),
]
