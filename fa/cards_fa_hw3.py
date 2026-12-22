# -*- coding: utf-8 -*-
# 泛函分析第三章习题卡: 一题一卡 (方案 A). tag fa:<题号>; 正面=题面, 背面=结论+关键一步.
# 公式行内 $...$, 分段 <br><br>, 小问 "- "; 比较符写 &lt; / &gt;, 内积 \lang{}...\rang.

CARDS = [
(
r"fa:3.1-1",
r"**ch03 · 3.1-1 (疏朗集的等价刻画)**<br><br>设 $A$ 是度量空间 $(X,d)$ 的子集. 证明: $A$ 是疏朗集的充要条件是对任意非空开集 $U$, 存在非空开子集 $V\subset{}U$ 使得 $V\cap{}A=\emptyset$.",
r"($\Rightarrow$) $A$ 疏朗则 $\overline{A}$ 不含内点, 故 $U\not\subset\overline{A}$; 取 $V=U\setminus\overline{A}$ 即有 $V\cap{}A=\emptyset$.<br><br>($\Leftarrow$) 反设 $A$ 不疏朗, 则 $\overline{A}$ 含内点; 取内点所在开集 $U\subset\overline{A}$, 任意非空开子集 $V\subset{}U$ 都与 $A$ 相交, 与题设矛盾."
),
(
r"fa:3.1-2",
r"**ch03 · 3.1-2 (闭疏朗集作为边界)**<br><br>设 $A$ 是完备度量空间 $(X,d)$ 中的闭疏朗集. 证明: 存在开集 $U$ 以及闭集 $V$, 使得 $A=\partial{}U=\partial{}V$.",
r"- 取 $U=X\setminus{}A$: $A$ 闭故 $U$ 开; $A$ 疏朗无内点, $A$ 中每点都是 $U$ 的聚点, 故 $\partial{}U=A$.<br><br>- 取 $V=A$: $A$ 疏朗无内点, 故 $\partial{}V=\partial{}A=A$."
),
(
r"fa:3.1-4",
r"**ch03 · 3.1-4 (无限维空间不能写成可数列紧集之并)**<br><br>证明无限维的 Banach 空间不能分解成可列个相对列紧集的并集.",
r"反设 $X=\bigcup_{n=1}^\infty{}K_n$, 每个 $K_n$ 相对列紧. 相对列紧集的闭包是紧集, 而紧集在无限维赋范空间中疏朗, 故每个 $\overline{K}_n$ 疏朗. 由 Baire 纲定理, 完备度量空间是第二纲集, 不能写成可数个疏朗集之并, 矛盾."
),
(
r"fa:3.1-5",
r"**ch03 · 3.1-5 (有限维子空间不能覆盖无限维空间)**<br><br>设 $X$ 是无限维的 Banach 空间. 证明不存在一列有限维子空间 $\{L_n\}$, 使得 $X=\bigcup_{n=1}^{\infty}L_n$.",
r"反设成立. 有限维子空间在无限维空间中不含内点, 是疏朗集; 由 Baire 纲定理, 完备度量空间是第二纲集, 不能写成可数个疏朗集之并, 矛盾."
),
(
r"fa:3.2-1",
r"**ch03 · 3.2-1 (值域闭与到核距离的不等式)**<br><br>设 $X,Y$ 是 Banach 空间, $T\in{}B(X,Y)$. 证明: $R(T)$ 是闭的当且仅当存在 $c&gt;0$, 使得对任意 $x\in{}X$ 有 $c\|Tx\|\ge{}d(x,\ker{}T)$.",
r"$T$ 不必单射, 分解 $T=\pi\circ\tilde{T}$, 其中 $\pi:X\to{}X/\ker{}T$ 是商映射, $\tilde{T}:X/\ker{}T\to{}Y$ 单射. 对单射用定理: 值域闭等价于算子下有界, 即 $c\|\tilde{T}[x]\|\ge\|[x]\|$. 而 $\|[x]\|=\|x+\ker{}T\|=\inf_{x'\in\ker{}T}d(x,x')=d(x,\ker{}T)$, 且 $\tilde{T}[x]=Tx$, 故 $c\|Tx\|\ge{}d(x,\ker{}T)$."
),
(
r"fa:3.2-2",
r"**ch03 · 3.2-2 ($C[0,1]$ 按 $L^1$ 范数不完备)**<br><br>用范数等价定理证明: $C[0,1]$ 按范数 $\|f\|_1=\int_{[0,1]}|f(t)|dm(t)$ 不是 Banach 空间.",
r"即证 $\|\cdot\|_\infty$ 与 $\|\cdot\|_1$ 不等价. 已知 $\|f\|_1\le\|f\|_\infty$, 反之不成立. 取三角波列 $f_n(t)=\max\{0,1-nt\}$, 则 $\|f_n\|_\infty=1$, $\|f_n\|_1=1/(2n)$, 不存在 $C$ 使 $\|f\|_\infty\le{}C\|f\|_1$, 两范数不等价. 由范数等价定理, 按 $\|\cdot\|_1$ 不完备."
),
(
r"fa:3.2-3",
r"**ch03 · 3.2-3 (乘法算子的范数与可逆性)**<br><br>对 $\phi\in{}L^\infty[0,1]$, 定义 $L^2[0,1]$ 上乘法算子 $M_\phi(f)=\phi{}f$.<br><br>- 证明 $\|M_\phi\|=\|\phi\|_\infty$.<br><br>- 证明 $M_\phi$ 可逆当且仅当存在 $c&gt;0$, 使得 $|\phi(x)|&gt;c$ 对几乎处处 $x\in[0,1]$ 成立.",
r"- 范数: $|M_\phi{}f|=|\phi{}f|$, 积分得 $\|M_\phi{}f\|_2\le\|\phi\|_\infty\|f\|_2$, 故 $\|M_\phi\|\le\|\phi\|_\infty$. 反过来 $E_\varepsilon=\{x:|\phi(x)|\&gt;\|\phi\|_\infty-\varepsilon\}$ 有正测度, 取 $f=\chi_{E_\epsilon}/\sqrt{m(E_\epsilon)}$, 则 $\|M_\phi{}f\|_2&gt;\|\phi\|_\infty-\epsilon$, 开方得反向不等式.<br><br>- 可逆: 由单射下值域闭等价于下有界, $M_\phi$ 可逆当且仅当 $\|M_\phi{}f\|_2\ge{}c\|f\|_2$ 对一切 $f$ 成立, 即 $|\phi(x)|&gt;c$ a.e."
),
(
r"fa:3.2-4",
r"**ch03 · 3.2-4 (满射算子未必把闭集映成闭集)**<br><br>设 $X,Y$ 是 Banach 空间, $T\in{}B(X,Y)$ 且 $T$ 是满射. $T$ 是否一定为闭映射? 说明理由.",
r"不一定. 开映射定理只保证满射有界算子是开映射, 不保证把闭集映成闭集. 取投影 $\pi:X\oplus{}Y\to{}X$, 显然满射. 设 $\{e_n\}$ 是 $X$ 中无收敛子列的标准基, 闭集 $A=\{(e_n/n,e_n)\}$; 其像 $\pi(A)=\{e_n/n\}$ 以 $0$ 为聚点但不含 $0$, 不是闭集, 故 $\pi$ 不是闭映射."
),
(
r"fa:3.2-5",
r"**ch03 · 3.2-5 (满射算子的原像可保收敛)**<br><br>设 $X,Y$ 是 Banach 空间, $T\in{}B(X,Y)$ 且 $TX=Y$. 证明: 存在常数 $N$, 使得对 $Y$ 中任何收敛于 $y_0$ 的点列 $\{y_n\}$, 都可找到 $X$ 中的点列 $\{x_n\}$, 满足 $\|x_n\|\le{}N\|y_n\|$, $Tx_n=y_n$, 且 $x_n\to{}x_0$.",
r"由开映射定理的球形推论, 满射有界算子存在 $M&gt;0$, 每个 $y=Tx$ 可取原像 $x$ 满足 $\|x\|\le{}M\|y\|$. 直接这样选出的 $\{x_n\}$ 不能保证收敛: 对 $y_0$ 取原像 $x_0$, 再对 $y_n-y_0$ 取原像 $x_n-x_0$, 则 $x_n\to{}x_0$ 随 $y_n\to{}y_0$ 成立."
),
(
r"fa:3.2-7",
r"**ch03 · 3.2-7 (Fourier 变换不满射)**<br><br>已知 Fourier 变换 $\mathcal{F}:f\mapsto\hat{f}$, $\hat{f}(\xi)=\int_{\mathbb{R}}f(x)e^{-2\pi{}ix\xi}dx$ 是从 $L^1(\mathbb{R})$ 到 $c_0(\mathbb{R})$ 的单射.<br><br>- 令 $f(x)=\chi_{[-n,n]}(x)\sin{}x$, 计算 $\hat{f}$.<br><br>- 证明 $\mathcal{F}$ 不是满射.",
r"- 计算: $\sin{}x=(e^{ix}-e^{-ix})/(2i)$, 故 $\hat{f}(\xi)=-i\left(\frac{\sin(n(1-2\pi\xi))}{1-2\pi\xi}-\frac{\sin(n(1+2\pi\xi))}{1+2\pi\xi}\right)$.<br><br>- 不满射: 反设满射, 由开映射定理球形推论存在 $C$, 对所有 $f\in{}L^1$ 有 $\|f\|_{L^1}\le{}C\|\hat{f}\|_\infty$. 用 $f_n=\chi_{[-n,n]}\sin{}x$ 检验: $\|f_n\|_{L^1}$ 随 $n$ 线性增长, 而 $\|\hat{f}_n\|_\infty$ 增长远慢于它, 不等式不可能对所有 $n$ 成立."
),
(
r"fa:3.2-9",
r"**ch03 · 3.2-9 (幂等算子与直和分解)**<br><br>设 $X$ 为线性空间, $P$ 为 $X$ 上幂等算子.<br><br>- 证明 $I-P$ 也是幂等算子.<br><br>- 记 $L_P=\{x:Px=x\}$, $L_{I-P}=\{x:Px=0\}$, 证明 $X=L_P\oplus{}L_{I-P}$.<br><br>- 设 $X=E\oplus{}L$, 对 $x=y+z$ ($y\in{}E$, $z\in{}L$) 规定 $P_E x=y$, 证明 $P_E$ 幂等, 且 $E=R(P_E)$, $L=\ker{}P_E$.",
r"- $P^2=P$, 而 $(I-P)^2=I-2P+P^2=I-P$, 故 $I-P$ 幂等.<br><br>- 任意 $x=Px+(x-Px)$, $Px\in{}L_P$, $x-Px\in{}L_{I-P}$, 故和为全空间; 若 $y\in{}L_P\cap{}L_{I-P}$, 则 $Py=y=0$, 交为零, 直和成立.<br><br>- $P_E^2x=P_Ey=y=P_Ex$, 幂等; $y\in{}E$ 时 $P_Ey=y$, 故 $E=R(P_E)$; $z\in{}L$ 时 $P_Ez=0$, 故 $L=\ker{}P_E$."
),
(
r"fa:3.2-12",
r"**ch03 · 3.2-12 (共轭泛函逐点有界蕴含算子有界)**<br><br>设 $X,Y$ 都是 Banach 空间, $T$ 是 $X\mapsto{}Y$ 的线性算子. 证明: 如果对每个 $f\in{}Y^*$, $f(Tx)$ 作为 $X$ 上的泛函连续, 那么 $T\in{}B(X,Y)$.",
r"记 $F_f(x)=f(Tx)$. 由题设 $F_f$ 是连续线性泛函, 对每个 $x$ 点点有界. 由共鸣定理, $\sup_{f\in{}Y^*}\|F_f\|&lt;\infty$, 即 $\sup_{f\in{}Y^*}\|f\circ{}T\|&lt;\infty$, 由此 $\|T\|$ 有界, 故 $T$ 连续."
),
(
r"fa:3.2-13",
r"**ch03 · 3.2-13 (强范数下的闭图像定理转移)**<br><br>设 $(E,\|\cdot\|)$ 是 Banach 空间, $(F,\|\cdot\|_1)$ 是赋范线性空间. 若 $F$ 上还有范数 $\|\cdot\|_2$ 使 $(F,\|\cdot\|_2)$ 完备, 且 $\|\cdot\|_2$ 强于 $\|\cdot\|_1$, 证明: 任何 $E\mapsto(F,\|\cdot\|_1)$ 的有界线性算子 $T$ 也是 $E\mapsto(F,\|\cdot\|_2)$ 上的有界线性算子.",
r"$\|\cdot\|_2$ 强于 $\|\cdot\|_1$, 故 $\|\cdot\|_2$ 收敛蕴涵 $\|\cdot\|_1$ 收敛. 已知 $T:(E,\|\cdot\|)\to(F,\|\cdot\|_1)$ 有界, 图像在 $\|\cdot\|_1$ 下闭; 同一序列在同一空间极限唯一, 图像在 $\|\cdot\|_2$ 下也闭. 由闭图像定理, $T$ 在 $\|\cdot\|_2$ 下连续, 即有界."
),
(
r"fa:3.2-14",
r"**ch03 · 3.2-14 (连续函数限制下的闭图像)**<br><br>设 $T$ 是 $L^2[0,1]$ 上有界线性算子, 如果 $T$ 把 $L^2[0,1]$ 中连续函数映成连续函数, 证明 $T$ 是 $C[0,1]$ 上有界线性算子.",
r"限制 $S=T|_{C[0,1]}$ 看作 $C[0,1]\to{}C[0,1]$ 的算子. 设 $f_n\to{}f$ 一致, $Sf_n\to{}g$ 一致. 一致收敛推出 $L^2$ 收敛, 故 $f_n\to{}f$ ($L^2$), $Tf_n\to{}Tf$ ($L^2$); 而 $Sf_n\to{}g$ 一致, 极限唯一, 两连续函数 $L^2$ 相等则处处相等, 故 $Tf=g$, 图像闭. $C[0,1]$ 完备, $D(S)=C[0,1]$ 闭, 闭图像定理给 $S$ 连续有界."
),
(
r"fa:3.2-15",
r"**ch03 · 3.2-15 (泛函连续集包含与范数强弱)**<br><br>设 $X$ 为线性空间, $\|\cdot\|_1,\|\cdot\|_2$ 是 $X$ 上两个范数. 如果凡对 $\|\cdot\|_1$ 连续的线性泛函也对 $\|\cdot\|_2$ 连续, 证明存在 $c&gt;0$, 使对一切 $x\in{}X$ 有 $\|x\|_1\le{}c\|x\|_2$.",
r"反设 $\|\cdot\|_1$ 不由 $\|\cdot\|_2$ 控制, 取单位向量列 $x_n$ 使 $\|x_n\|_1=1$ 而 $\|x_n\|_2\to0$. 由 Hahn-Banach 延拓定理, 存在 $f_n\in(X,\|\cdot\|_1)^*$ 满足 $f_n(x_n)=1$, $\|f_n\|_{(X,\|\cdot\|_1)^*}=1$, 其关于 $\|\cdot\|_1$ 连续. 由题设它也关于 $\|\cdot\|_2$ 连续, 但 $\|x_n\|_2\to0$ 时 $f_n(x_n)=1\not\to0$, 矛盾."
),
(
r"fa:3.2-16",
r"**ch03 · 3.2-16 (共鸣定理中完备性不可少)**<br><br>举例说明共鸣定理中空间完备性的假设不可除去.",
r"取有限支撑实序列 $c_{00}$ 按 $l^2$ 范数, 不完备. 定义 $f_n(x)=nx_n$. 每个有限支撑 $x$ 只有有限个非零坐标, 对大 $n$ 有 $f_n(x)=0$, 故点点有界; 但 $\|f_n\|=n\to\infty$, 泛函范数不一致有界, 共鸣定理结论失效."
),
(
r"fa:3.2-20",
r"**ch03 · 3.2-20 (Fourier 部分和算子与共鸣定理)**<br><br>设 $C_{2\pi}$ 是周期 $2\pi$ 的连续函数全体. 记部分和 $S_n(x)(t)=\frac{a_0}{2}+\sum_{k=1}^{n}(a_k\cos{}kt+b_k\sin{}kt)$.<br><br>- 写出 $S_n(x)$ 的 Dirichlet 核积分表示.<br><br>- 证明 $S_n:C_{2\pi}\to{}C_{2\pi}$ 有界, 并求 $\|S_n\|$.<br><br>- 证明 $\lim_{n\to\infty}\|S_n\|=\infty$.<br><br>- 由此说明存在连续周期函数, 其 Fourier 级数不一致收敛.<br><br>- 搬到 $L^1[0,2\pi]$, 说明存在可积函数, 其 Fourier 级数在 $L^1$ 中不收敛.",
r"- 代回 $a_k,b_k$ 并用等比求和, $\frac12+\sum_{k=1}^n\cos{}ku=\frac{\sin((2n+1)u/2)}{2\sin(u/2)}$, 得 $S_n(x)(s)=\frac{1}{2\pi}\int_0^{2\pi}x(t)\frac{\sin((2n+1)(t-s)/2)}{\sin((t-s)/2)}dt$.<br><br>- 线性由积分线性性给出; 上界由核绝对值积分估计, 取 $x(t)=\operatorname{sign}(D_n(t-s))$ 再用连续函数逼近得下界, 换元后 $\|S_n\|=\frac1\pi\int_0^\pi\left|\frac{\sin(2n+1)t}{\sin{}t}\right|dt$.<br><br>- 下界: $\|S_n\|\ge\frac1\pi\int_0^\pi\frac{|\sin(2n+1)t|}{t}dt$, 换元 $u=(2n+1)t$ 后分段估计 $\int_{k\pi}^{(k+1)\pi}|\sin{}u|/udu\ge2/((k+1)\pi)$, 调和级数发散, 故 $\|S_n\|\to\infty$.<br><br>- 由共鸣定理, 若所有连续周期函数的 Fourier 级数都一致收敛(必点点有界), 则 $\sup_n\|S_n\|&lt;\infty$, 与上条矛盾.<br><br>- 同一套范数估计搬到 $L^1\to{}L^1$, $\|S_n\|$ 仍无界, 共鸣定理给出 $L^1$ 中不收敛的可积函数."
),
(
r"fa:3.2-21",
r"**ch03 · 3.2-21 (周期 Fourier 系数映射不满射)**<br><br>已知 Fourier 级数 $f\mapsto\{\hat{f}(n)\}_{n\in\mathbb{Z}}$ 是从 $L^1([0,2\pi])$ 到 $c_0(\mathbb{Z})$ 的单射, 证明这个映射不是满射.",
r"反设满射, 由开映射定理球形推论存在 $C$, 对所有 $f\in{}L^1([0,2\pi])$ 有 $\|f\|_{L^1}\le{}C\|\hat{f}\|_\infty$. 取 Dirichlet 核 $D_N(t)=\sum_{k=-N}^Ne^{ikt}$; 由 3.2-20(3) 知 $\|D_N\|_{L^1}\to\infty$, 而正交性给出 $\hat{D}_N(m)=\chi_{|m|\le{}N}$, 故 $\|\hat{D}_N\|_\infty=1$, 不存在这样的 $C$, 矛盾."
),
(
r"fa:3.3-2",
r"**ch03 · 3.3-2 (积分算子的共轭)**<br><br>设 $K(s,t)\in{}C([0,1]\times[0,1])$, 在 $L^2[0,1]$ 上作 $(Kf)(s)=\int_0^1K(s,t)f(t)dt$. 求出 $K^*$ 的表达式.",
r"由 Hilbert 共轭关系 $\lang{}Kf,g\rang=\lang{}f,K^*g\rang$, 用 Fubini 交换积分序: $\lang{}Kf,g\rang=\int_0^1\left(\int_0^1K(s,t)f(t)dt\right)\bar{g(s)}ds=\int_0^1f(t)\overline{\left(\int_0^1\bar{K(s,t)}g(s)ds\right)}dt$, 故 $(K^*g)(t)=\int_0^1\bar{K(s,t)}g(s)ds$, 即 $K^*(t,s)=\bar{K(s,t)}$."
),
(
r"fa:3.3-4",
r"**ch03 · 3.3-4 (乘法算子在 Hilbert 与 Banach 下的共轭)**<br><br>对 $\phi\in{}L^\infty([0,1])$ 定义 $M_\phi{}f=\phi{}f$, $f\in{}L^2([0,1])$, 复值平方可积空间.<br><br>- 视为 Hilbert 空间, 计算 $M_\phi^*$.<br><br>- 视为 Banach 空间, 计算 $M_\phi^*$.",
r"- Hilbert: $\lang{}M_\phi{}f,g\rang=\int_0^1\phi(t)f(t)\bar{g(t)}dt=\int_0^1f(t)\bar{\bar{\phi(t)}g(t)}dt$, 故 $(M_\phi^*g)(t)=\bar{\phi(t)}g(t)$, 即 $M_\phi^*=M_{\bar{\phi}}$.<br><br>- Banach: 由 $(M_\phi^*f)x=f(M_\phi x)$, 经 Riesz 表示, $f$ 对应 $g\in{}L^2$ 满足 $f(h)=\int_0^1h(t)\bar{g(t)}dt$, 则 $M_\phi^*f$ 对应 $\bar{\phi}g$; 即在 $f\mapsto{}g$ 的对应下, $M_\phi^*f$ 对应 $\bar{\phi}g$."
),
(
r"fa:3.3-5",
r"**ch03 · 3.3-5 (右移算子的范数与共轭)**<br><br>设 $T$ 是 $l^p$ ($1\le{}p&lt;\infty$) 上有界线性算子, $Te_n=e_{n+1}$, $e_n$ 为第 $n$ 位为 $1$ 其余为 $0$ 的数列. 求出 $\|T\|$ 及 $T^*$.",
r"$T$ 是右移: $T(x_1,x_2,\ldots)=(0,x_1,x_2,\ldots)$, 保 $l^p$ 范数, 故 $\|T\|=1$. Banach 共轭满足 $(T^*f)x=f(Tx)$, 写成双线性等式 $\lang{}x,T^*y\rang=\lang{}Tx,y\rang$, 故 $T^*$ 是左移: $T^*(y_1,y_2,\ldots)=(y_2,y_3,\ldots)$."
),
(
r"fa:3.3-6",
r"**ch03 · 3.3-6 (酉算子的等距满射刻画)**<br><br>设 $U$ 是 Hilbert 空间 $H$ 上的有界算子. 证明: $U$ 是酉算子当且仅当 $U$ 是满射且等距, 即 $\|Ux\|=\|x\|$ 对一切 $x\in{}H$ 成立.",
r"($\Rightarrow$) $U$ 酉则 $U^*U=UU^*=I$; $\|Ux\|^2=\lang{}Ux,Ux\rang=\lang{}x,U^*Ux\rang=\|x\|^2$, 等距; 对任意 $y$, 取 $x=U^*y$ 有 $Ux=y$, 满射.<br><br>($\Leftarrow$) 等距给出 $U^*U=I$; 满射保证 $U$ 可逆, 故 $U^*U=UU^*=I$, $U$ 酉."
),
(
r"fa:3.3-7",
r"**ch03 · 3.3-7 (自伴算子的二次型实值判据)**<br><br>设 $T$ 是复 Hilbert 空间 $H$ 上的有界算子. 证明: $T$ 是自伴算子当且仅当对任意 $x\in{}H$, $\lang{}Tx,x\rang$ 都是实值的.",
r"($\Rightarrow$) $T^*=T$ 时, $\lang{}Tx,x\rang=\lang{}x,T^*x\rang=\lang{}x,Tx\rang=\bar{\lang{}Tx,x\rang}$, 故为实数.<br><br>($\Leftarrow$) 若 $\lang{}Tx,x\rang$ 恒为实数, 同一等式给出 $\lang{}Tx,x\rang=\overline{\lang{}Tx,x\rang}$, 即 $T^*=T$, 自伴."
),
(
r"fa:3.3-8",
r"**ch03 · 3.3-8 (投影算子自伴)**<br><br>设 $P$ 是 Hilbert 空间 $H$ 到闭线性子空间 $L$ 的投影, 证明 $P$ 是自伴算子.",
r"对任意 $x\in{}H$, 正交分解 $x=Px+(x-Px)$, $Px\in{}L$, $x-Px\in{}L^\perp$. 对任意 $y$, $\lang{}Px,y\rang=\lang{}Px,Py+(y-Py)\rang=\lang{}Px,Py\rang=\lang{}Px+(x-Px),Py\rang=\lang{}x,Py\rang=\lang{}x,P^*y\rang$, 故 $P^*=P$."
),
(
r"fa:3.3-11",
r"**ch03 · 3.3-11 (可逆性在共轭下保持)**<br><br>设 $X,Y$ 是 Banach 空间, $T\in{}B(X,Y)$, 则 $T$ 可逆当且仅当 $T^*$ 可逆.",
r"$T$ 可逆当且仅当双射; 由逆算子定理, $T^{-1}\in{}B(Y,X)$ 有界线性, 则 $(T^{-1})^*\in{}B(X^*,Y^*)$, 且 $T^*(T^{-1})^*=(T^{-1})^*T^*=I$, 故 $T^*$ 可逆, 反之同理."
),
(
r"fa:3.3-12",
r"**ch03 · 3.3-12 (满射与共轭下有界)**<br><br>设 $X,Y$ 是 Banach 空间, $T\in{}B(X,Y)$. 证明: $T$ 是满射当且仅当 $T^*$ 是下有界的, 即存在 $c&gt;0$, 使对任意 $y^*\in{}Y^*$ 有 $\|T^*y^*\|\ge{}c\|y^*\|$.",
r"由单射下值域闭等价于算子下有界, 只需证 $T$ 满射当且仅当 $T^*$ 单射且值域闭. $T$ 满射则 $R(T)=Y$ 闭, 且 $\ker{}T^*=R(T)^\perp=Y^\perp=\{0\}$, 故 $T^*$ 单射; 由闭值域定理, $R(T)$ 闭等价于 $R(T^*)$ 闭. 反之同理."
),
]
