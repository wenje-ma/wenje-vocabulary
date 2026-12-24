- 什么是正则曲线?

$r'(t)\ne0$ 处处成立即为正则曲线.

- 求 $r(t)=(a\cos{}t,a\sin{}t,bt)$ 从 $0$ 到 $t$ 的弧长, 并写出它的弧长参数化.

$r'=(-a\sin{}t,a\cos{}t,b)$, $|r'|=\sqrt{a^2+b^2}$, 故 $s=\int_0^t|r'|dt=\sqrt{a^2+b^2}t$, 反解得 $t=\frac{s}{\sqrt{a^2+b^2}}$. 弧长参数化为 $$ r(s)=(a\cos\frac{s}{\sqrt{a^2+b^2}},a\sin\frac{s}{\sqrt{a^2+b^2}},b\frac{s}{\sqrt{a^2+b^2}}). $$

- 为什么 $\dot{t}\perp{}t$?

$|t|^2=1$ 求导得 $2\langle{}t,\dot{t}\rangle=0$, 即 $\dot{t}\perp{}t$.

- 陈述空间曲线的曲率 $\kappa$, 法向向量 $n$, 副法向向量 $b$, 挠率 $\tau$ 的定义.

弧长参数下 $\kappa=|\dot{t}|$, $n=\dot{t}/|\dot{t}|$, $b=t\wedge{}n$, $\tau=-\langle\dot{b},n\rangle$.

- 陈述 $\kappa,\tau$ 都是常数时曲线都有哪些种类?

$\kappa=0$ 为直线; $\kappa>0$, $\tau=0$ 为半径 $1/\kappa$ 的圆; $\kappa>0$, $\tau\ne0$ 为圆柱螺线.

- 把弧长参数曲线在 $s_0$ 处展开到三阶.

取 $s_0$ 处标架 $\{t_0,n_0,b_0\}$, Taylor 三阶展开为 $$ r(s)-r(s_0)=(s-s_0)t_0+\frac12\kappa_0n_0(s-s_0)^2+\frac16(-\kappa_0^2{}t_0+\kappa_0\tau_0b_0+\kappa_0'n_0)(s-s_0)^3+O((s-s_0)^4). $$

- 默写并证明曲线基本定理.

给定 $\kappa\in{}C^1$ (平面) 或 $\kappa>0,\tau\in{}C^1$ (空间), 存在唯一 (模保向等距) 的弧长参数曲线以它们为曲率, 挠率. 将空间 Frenet 方程并上 $\dot{r}$ (平面情形令 $\tau=0$ 即可): $\begin{bmatrix}\dot{r}\\\dot{t}\\\dot{n}\\\dot{b}\end{bmatrix}=\begin{bmatrix}1&amp;0&amp;0\\0&amp;\kappa&amp;0\\-\kappa&amp;0&amp;\tau\\0&amp;-\tau&amp;0\end{bmatrix}\begin{bmatrix}t\\n\\b\end{bmatrix}$. 系数连续, 在紧区间上满足 Lipschitz 条件, 由一阶方程组的解的存在唯一性, 存在局部唯一解.

- 曲线每点的法平面都过同一定点, 这条曲线落在哪里?

设定点为原点 (否则平移). 法平面过原点即 $\langle{}r,t\rangle=0$. 猜想曲线落在球面上, 即只需证明 $|r|$ 为常数. 于是尝试计算 $\frac{d}{ds}|r|^2=2\langle{}r,r'\rangle=0$, 则 $|r|$ 为常数, 曲线的确落在球面上.

- 什么是包络?

包络是与族中每条曲线都相切的曲线.

- 为什么 $\dot{t}=\kappa{}n$?

平面内与 $t$ 垂直的方向只有 $\pm{}n$ 方向, 故 $\dot{t}$ 必沿 $n$. 定义 $|\dot{t}|=\kappa$, 则 $\dot{t}=|\dot{t}|n=\kappa{}n$.

- 刚体运动 $\tilde{r}=Ar+b$, $A^{\mathsf{T}}A=I$ 下, $\kappa$ 与 $\tau$ 分别怎么变?

$\det{}A=1$ 保向等距变换, 弧长, $\kappa,\tau$ 不变; $\det{}A=-1$ 反向等距变换, 弧长与 $\kappa$ 不变, 混合积带行列式符号, $\tilde\tau=-\tau$.

- 平面等距变换的一般形式是什么?

等距变换的形式为 $F(x)=Ax+b_0$, $A^{\mathsf{T}}A=I_2$.

- 球面曲线的 $\kappa,\tau$ 满足什么充要条件?

将 $r$ 沿 Frenet 标架分解 $r=\langle{}r,t\rangle{}t+\langle{}r,n\rangle{}n+\langle{}r,b\rangle{}b$. 已知 $\langle{}r,t\rangle=0$, 则尝试对其求导得 $1+\kappa\langle{}r,n\rangle=0$, 得到 $\langle{}r,n\rangle=-\frac1\kappa$; 进而尝试对 $\langle{}r,n\rangle=-\frac1\kappa$ 求导得 $\langle{}r,b\rangle=-\frac1\tau(\frac1\kappa)'$. 因此 $r=-\frac1\kappa{}n-\frac1\tau(\frac1\kappa)'b$. 已知 $|r|$ 为常数, 则 $|r|^2=(\frac1\kappa)^2+(\frac1\tau(\frac1\kappa)')^2=\mathrm{const}$.

- 证明单位球面上光滑闭曲线满足 $\oint\frac\tau\kappa{}ds=0$.

只有 $\langle{}r,b\rangle$ 同时含 $\kappa,\tau$, 因此尝试对其求导得 $\langle{}r,b\rangle'=\langle{}t,b\rangle+\langle{}r,-\tau{}n\rangle=\frac\tau\kappa$. 又已知光滑闭曲线围道积分为 $0$, 则对两侧直接积分得 $\oint\frac\tau\kappa{}ds=0$.

- 切线过定点是什么曲线? 主法线过定点呢?

由张量 (此处退化为向量) 可知, 过定点即 (不妨设) 过原点. 设曲线 $r(s)$, 切向量 $t:=\dot{r}(s)$. 由于切线恒过原点, 则过点 $r(s)$ 与原点的切线方程为 $r(s)+\lambda{}t(s)=0$. 两侧对 $s$ 求导, 代入 Frenet 标架得 $\kappa\equiv0$, 因此是直线. 由于法线恒过原点, 则过点 $r(s)$ 与原点的法线方程为 $r(s)+\lambda{}n(s)=0$. 两侧对 $s$ 求导, 代入 Frenet 标架得 $\kappa=1/\lambda$, $\tau\equiv0$, 因此是半径 $|\mu|$ 的圆.

- $r_1(t)=(t,t)$ 正则吗? $r_2(t)=(t^3,t^3)$ 正则吗?

$r_1'=(1,1)\ne(0,0)$ 处处正则; $r_2'=(3t^2,3t^2)$ 在 $t=0$ 为零, 该点不正则.

- $r(t)$ 换参数 $t=t(l)$, $t'(l)\ne0$ 后, 正则性是否仍然保持?

换参数 $r'(t(l))=r'(t)t'(l)$, $t'\ne0$ 故不为零, 正则性保持.

- 怎样判断一个参数是不是弧长参数?

$|r'(s)|\equiv1$ $\Leftrightarrow$ $s$ 为弧长参数.

- 默写弧长公式, 并从折线上确界证明弧长公式.

由微积分定义的弧长公式 $s=\int|r'|dt$. 在光滑曲线上, 定义折线上确界 $L=\sup_P\sum_i|r(t_i)-r(t_{i-1})|$, 其中 $t_i$ 为选取的节点, $P$ 为一种划分. 下证 $\sup_P\sum_i|r(t_i)-r(t_{i-1})|=\int_{a}^{b}|r'(t)|dt$. 上界. 由微积分基本定理, $r(t_{i})-r(t_{i-1})=\int{}r'dt$, 则依据三角不等式, $|r(t_{i})-r(t_{i-1})|\le\int|r'|dt$. 逐段求和并取 $\sup$ 得 $\sup_P\sum_i|r(t_i)-r(t_{i-1})|\le\int_{a}^{b}|r'(t)|dt$; 下界. 由于 $r'$ 一致连续, 定义 $\Delta{}t_i=(t-t_{i-1})<{}\delta$, 则 $|r'(t)-r'(t_{i-1})|<{}\epsilon$. 依据三角不等式,

$$
|r(t_{i})-r(t_{i-1})|\ge|r'(t_{i-1})\Delta{}t_i|-|\int_{t_{i-1}}^{t_{i}}(r'(t)-r'(t_{i-1}))dt|\ge|r'(t_{i-1})|\Delta{}t_i-\epsilon\Delta{}t_i. $$

求和令步长趋于零, 由 $\varepsilon$ 任意证毕.

- 证明 $E^3$ 中两点 $Q$ 与 $P$ 之间直线最短.

即证 $\int_{0}^{1}|r'|dt\ge|P-Q|$. 取单位方向 $u=\frac{P-Q}{|P-Q|}$. 由于垂线段最短, 即 $|r'|\ge\langle{}r',u\rangle$, 则两侧积分证毕. 等号当且仅当 $r'$ 恒与 $u$ 同向.

- 默写空间 Frenet 方程.

$\begin{bmatrix}\dot{t}\\\dot{n}\\\dot{b}\end{bmatrix}=\begin{bmatrix}0&\kappa&0\\-\kappa&0&\tau\\0&-\tau&0\end{bmatrix}\begin{bmatrix}t\\n\\b\end{bmatrix}$.

- 默写一般参数下的 $\kappa,\tau$ 公式.

$\kappa=\frac{|r'\wedge{}r''|}{|r'|^3}$, $\tau=\frac{(r',r'',r''')}{|r'\wedge{}r''|^2}$.

- 已知 Darboux 旋转向量满足 $\dot{e}=v\wedge{}e$, 其中 $e\in\{t,n,b\}$. 则其标架分解式是什么?

设 $v=\alpha{}t+\beta{}n+\gamma{}b$. 由于 $\dot{t}=v\wedge{}t$, $\dot{n}=v\wedge{}n$, $\dot{b}=v\wedge{}b$, 则 $v$ 分别与 $t$, $n$, $b$ 做内积得 $\alpha=\tau$, $\beta=0$, $\gamma=\kappa$. 即 $v=\tau{}t+\kappa{}b$.

- 圆柱螺线 $r(t)=(a\cos{}t,a\sin{}t,bt)$ 的 $\kappa,\tau$ 是多少?

依据一般参数下的曲率, 挠率公式, $r'=(-a\sin{}t,a\cos{}t,b)$, $|r'|=\sqrt{a^2+b^2}$; $r''=(-a\cos{}t,-a\sin{}t,0)$; $r'\wedge{}r''=(ab\sin{}t,-ab\cos{}t,a^2)$, $|r'\wedge{}r''|=a\sqrt{a^2+b^2}$; $r'''=(a\sin{}t,-a\cos{}t,0)$, $(r',r'',r''')=r'''\cdot(r'\wedge{}r'')=a^2b$. 故 $\kappa=\frac{a}{a^2+b^2}$, $\tau=\frac{b}{a^2+b^2}$.

- 切线像 $\tilde{r}=t$ 的曲率与挠率是多少?

依据一般参数下的曲率, 挠率公式, 设切线像的弧长参数为 $\sigma$, 则 $d\sigma=\kappa{}ds$, $\tilde{r}'=n$, $|r'|=1$, $\tilde{r}''=-t+\frac\tau\kappa{}b$, $\tilde{r}'\wedge\tilde{r}''=\frac\tau\kappa{}t+b$, $|\tilde{r}'\wedge\tilde{r}''|=\sqrt{1+(\frac\tau\kappa)^2}$, $\tilde{r}'''=-(1+(\frac\tau\kappa)^2)n+\frac1\kappa\frac{d}{ds}(\frac\tau\kappa)b$, $(r',r'',r''')=\frac1\kappa\frac{d}{ds}(\frac\tau\kappa)$, 因此 $\tilde\kappa=\sqrt{1+(\frac\tau\kappa)^2}$, $\tilde\tau=\frac{\frac{d}{ds}(\frac\tau\kappa)}{\kappa(1+(\frac\tau\kappa)^2)}$.

- 已知一般螺旋线的切线与一定方向成定角. 证明其满足&nbsp;$\tau=c\kappa$, 其中 $c$ 为常数.

设 $r(s)$ 为一般螺旋线, 则存在单位常向量 $a$ 使得 $t:=\dot{r}$ 满足 $\langle{}t,a\rangle=\mathrm{const}$. 两侧对 $s$ 求导得 $\langle\dot{t},a\rangle=0$, 代入 Frenet 标架得 $\kappa\langle{}n,a\rangle=0$. 因此设 $a=\cos\theta{}t+\sin\theta{}b$, 其中 $\theta$ 为 $t$ 与 $a$ 的夹角. 由题知 $a$ 与 $\theta$ 均为常数. 故两侧对 $s$ 求导得 $\tau=\cot\theta\kappa$.

- 单参数曲线族的包络满足什么方程组?

单参数曲线族 $F(x,y,\alpha)=0$ 的包络满足 $\begin{cases}F(x,y,\alpha)=0,\\F_{\alpha}(x,y,\alpha)=0,\end{cases}$ 每个 $\alpha$ 对应的曲线族中选出的一个点, 满足 1-落在曲线族里, 2-是包络曲线在每个 $\alpha$ 对应的曲线的切点.

- 解出来为什么还要筛?

因为解集可以是包络, 也可以是脊线. 后者是各族成员奇点 (如曲线族的起点) 的轨迹, 后者不相切, 需代回验证切触.

- 半径 $R$ 的圆沿 $Ox^1$ 轴无滑动滚动时, 附连曲线族的包络条件化成了什么方程?

定义固定坐标系为 $Ox^1x^2$, 附着在球心的坐标系 $C\tilde{x}^1\tilde{x}^2$, 前者相对地面静止, 后者相对球静止. 定义滚动的角度为 $\alpha$, 圆上的参数为 $\theta$. 则存在两个切向量: 固定 $\alpha$, 改变 $\theta$ 的 $\partial_\theta{}r$, 这实际上就是圆的切线. 固定 $\theta$, 改变 $\alpha$ 的 $\partial_\alpha{}r$, 这是圆上固定一点, 随着 $\alpha$ 变化的摆线. 因此, 当 $\partial_\theta{}r$ 与 $\partial_\alpha{}r$ 共线时, 这正是摆线所求的切点. 因此 $\frac{\partial{}F}{\partial\alpha}=0$ 在本题里有更精细的刻画: $\det(\partial_\theta{}r,\partial_\alpha{}r)=0$. 即此时的方程变为: $\begin{cases}F(x,y,\alpha)=0,\\\det(\partial_\theta{}r,\partial_\alpha{}r)=0.\end{cases}$

- 指出从哪一项开始离开密切平面.

Taylor 三阶展开式的前两阶都在 $\operatorname{span}\{t_0,n_0\}$ 内, 从三阶项起有 $b_0$ 分量, 故从第三项起离开密切平面.

- 说明 "密切" 二字的含义.

曲线与密切平面的切触阶至少为二阶, 比一般相切 "更贴身", 所以叫 "密切".

- 证明 $\tau\equiv0$ 等价于曲线落在某张平面内.

$\tau\equiv0$ 时 $\dot{b}=-\tau{}n=0$, $b$ 为常向量, 于是原来的第三项不存在, 曲线始终落在密切平面内.

- $r(u,v)=(u,v,u^2+v^2)$ 是正则参数曲面吗?

$r_1=(1,0,2u)$, $r_2=(0,1,2v)$, $r_1\wedge{}r_2=(-2u,-2v,1)\ne0$ 处处成立, 故是正则参数曲面.

- 陈述正则参数化曲面 $r(u,v)$ 的第一基本形式.

$I=\langle{}dr,dr\rangle=\langle{}r_\alpha,r_\beta\rangle{}du^\alpha{}du^\beta$.

- 陈述正则参数化曲面 $r(u,v)$ 的第二基本形式 (两种写法).

$$ II=\langle{}r_{\alpha\beta},n\rangle{}du^\alpha{}du^\beta=\langle{}dr,-dn\rangle=\langle{}Wv,v\rangle. $$ 后者来源于对 $\langle{}dr,n\rangle=0$ 两侧求导: $\langle{}dr,dn\rangle+\langle{}d^2r,n\rangle=0$, 移项即证毕.

- 陈述第一类&nbsp;Christoffel 符号的定义.

定义 $\Gamma_{\alpha\beta\gamma}=\langle{}r_{\alpha\beta},r_{\gamma}\rangle$.

- 法曲率 $k_n$ 与 Weingarten 变换 $W$ 是什么关系?

法曲率是 $W$ 在 $v$ 上的 Rayleigh 商: $k_n(v)=\frac{\langle{}Wv,v\rangle}{\langle{}v,v\rangle}$.

- 默写单位法向 $n$ 的定义.

$n=\frac{r_1\wedge{}r_2}{|r_1\wedge{}r_2|}$.

- 第一基本形式在新参数 $(\tilde{u},\tilde{v})$ 下的矩阵式.

原来的矩阵式为 $I=\begin{bmatrix}du&dv\end{bmatrix}g\begin{bmatrix}du\\dv\end{bmatrix}$. 换元意味着 $u=u(\tilde{u},\tilde{v})$, $v=v(\tilde{u},\tilde{v})$, 则 $\begin{bmatrix}\tilde{r}_{\tilde{u}}&\tilde{r}_{\tilde{v}}\end{bmatrix}=\begin{bmatrix}r_u,r_v\end{bmatrix}J$, 其中 $J=\begin{bmatrix}\partial{u}/\partial\tilde{u}&\partial{v}/\partial\tilde{u}\\\partial{u}/\partial\tilde{v}&\partial{v}/\partial\tilde{v}\end{bmatrix}$. 则 $\tilde{g}=J^\top{}gJ$, 新矩阵式为 $I=\begin{bmatrix}d\tilde{u}&d\tilde{v}\end{bmatrix}\tilde{g}\begin{bmatrix}d\tilde{u}\\d\tilde{v}\end{bmatrix}$.

- 面积微元为什么是 $\sqrt{g_{11}g_{22}-g_{12}^2}du^1du^2$?

小矩形之像近似为以 $r_1du^1$, $r_2du^2$ 为邻边的平行四边形, 面积是 $$ |r_1\wedge{}r_2|du^1du^2=\sqrt{g_{11}g_{22}-g_{12}^2}du^1du^2. $$

- 计算图 $z=f(x,y)$ 的第一基本形式.

图的参数方程为 $r(x,y)=(x,y,f(x,y))$. 则 $r_x=(1,0,f_x)$, $r_y=(0,1,f_y)$. 进而 $g_{11}=1+f_x^2$, $g_{12}=f_xf_y$, $g_{22}=1+f_y^2$, $$ I=(1+f_x^2)dx^2+2f_xf_ydxdy+(1+f_y^2)dy^2. $$

- 反向参数变换下 $II$ 怎么变, 为什么 $I$ 不受影响?

反向变换时 $\det{}J<{}0$. 这是因为 $\tilde{r}_1\wedge\tilde{r}_2=\det{}Jr_1\wedge{}r_2$, 故 $\tilde{n}=\operatorname{sgn}(\det{}J)n$, 于是 $\tilde{II}=\operatorname{sgn}(\det{}J)II$: 同向不变, 反向变号. $I$ 里不出现 $n$, 只出现了 $J^{\mathsf{T}}gJ$, 故与定向无关.

- 图 $z=f(x,y)$ 的第二基本形式系数怎么写?

图的参数方程为 $r(x,y)=(x,y,f(x,y))$. 则 $r_x=(1,0,f_x)$, $r_y=(0,1,f_y)$, $r_x\wedge{}r_y=(-f_x,-f_y,1)$. $|r_x\wedge{}r_y|=\sqrt{1+f_x^2+f_y^2}$, $n=\frac{r_x\wedge{}r_y}{|r_x\wedge{}r_y|}=\frac{(-f_x,-f_y,1)}{\sqrt{1+f_x^2+f_y^2}}$. 进而 $r_{xx}=(0,0,f_{xx})$, $r_{xy}=(0,0,f_{xy})$, $r_{yy}=(0,0,f_{yy})$, $b_{11}=\frac{f_{xx}}{\sqrt{1+f_x^2+f_y^2}}$, $b_{12}=\frac{f_{xy}}{\sqrt{1+f_x^2+f_y^2}}$, $b_{22}=\frac{f_{yy}}{\sqrt{1+f_x^2+f_y^2}}$. 综上, $$ II=\frac{f_{xx}}{\sqrt{1+f_x^2+f_y^2}}dx^2+2\frac{f_{xy}}{\sqrt{1+f_x^2+f_y^2}}dxdy+\frac{f_{yy}}{\sqrt{1+f_x^2+f_y^2}}dy^2. $$

- 怎样在固定一点把 $g_{\alpha\beta}$, $b_{\alpha\beta}$ 同时化成 $\delta_{\alpha\beta}$ 与 $\mathrm{diag}(k_1,k_2)$?

取该点的单位正交主方向 $e_\alpha$ 作基即可. 此时 $g_{\alpha\beta}=\langle{}e_{\alpha},e_{\beta}\rangle=\delta_{\alpha\beta}$. 而主方向 $v^\beta$, 主曲率 $k$ 满足 $b_{\alpha\beta}v^{\beta}=kg_{\alpha\beta}v^{\beta}$, 此时化为 $b_{\alpha\beta}v^{\beta}=k\delta_{\alpha\beta}v^{\beta}$. 解此特征根方程可得 $b_{\alpha\beta}=\operatorname{diag}(k_1,k_2)$, 此时 $v=e$.

- 第一, 第二类 Christoffel 符号的转化公式是怎么来的?

只需在 $\partial_{\alpha}r_{\beta}=\Gamma_{\alpha\beta}^{\gamma}r_{\gamma}+b_{\alpha\beta}n$ 两侧对 $r_{\gamma}$ 做内积: $\Gamma_{\alpha\beta\gamma}:=\langle{}r_{\alpha\beta},r_{\varepsilon}\rangle=g_{\varepsilon\gamma}\Gamma_{\alpha\beta}^{\varepsilon}$.

- 推导 Christoffel 符号的非内积表示.

计算 $\partial_{\gamma}g_{\alpha\beta}$, 利用 Gauss 公式得 $\partial_{\alpha}g_{\beta\gamma}=\Gamma^{\epsilon}_{\alpha\gamma}g_{\epsilon\beta}+\Gamma^{\epsilon}_{\alpha\beta}g_{\epsilon\gamma}$, 同理, 轮换指标可得 $\partial_{\beta}g_{\alpha\gamma}=\Gamma^{\epsilon}_{\alpha\beta}g_{\epsilon\gamma}+\Gamma_{\beta\gamma}^{\epsilon}g_{\epsilon\alpha}$ $\partial_{\gamma}g_{\alpha\beta}=\Gamma^{\epsilon}_{\alpha\gamma}g_{\epsilon\beta}+\Gamma_{\beta\gamma}^{\epsilon}g_{\epsilon\alpha}$ 联立解得 $\Gamma^{\epsilon}_{\alpha\beta}=\frac12g^{\epsilon\gamma}(\partial_{\alpha}g_{\beta\gamma}+\partial_{\beta}g_{\alpha\gamma}-\partial_{\gamma}g_{\alpha\beta})$.

- 默写自然标架的运动方程, 分别叫什么.

$\begin{cases}\partial_{\beta}r=r_{\beta},\\\partial_{\alpha}r_{\beta}=\Gamma^{\gamma}{}_{\alpha\beta}r_{\gamma}+b_{\alpha\beta}n,\\\partial_{\beta}n=-b^{\gamma}{}_{\beta}r_{\gamma}.\end{cases}$ 第一个平凡成立故无名字; 第二个为 Gauss 公式; 第三个为 Weingarten 公式.

- 主曲率 $\kappa_\alpha$, 主方向 $e_\alpha$ 的来源.

依据对角化引理, Weingarten 变换 $W(v)=-dn(v)$ 会将 $v$ 正交化为 $W(e_{\alpha})=\kappa_{\alpha}e_{\alpha}$, $\alpha=1,2$. $\kappa_{\alpha}$ 为主曲率, $e_{\alpha}$ 为主方向.

- 求 $r=r(u^1,u^2)$ 的二阶导数, 怎么拆成切向与法向两部分, 法向系数是什么?

$\dot{r}=r_{\alpha}\dot{u}^{\alpha}$, $\ddot{r}=r_{\alpha\beta}\dot{u}^{\alpha}\dot{u}^{\beta}+r_{\gamma}\ddot{u}^{\gamma}$. 代入 $r_{\alpha\beta}=\Gamma^\gamma{}_{\alpha\beta}r_\gamma+b_{\alpha\beta}n$ 得 $\ddot{r}=(\ddot{u}^\gamma+\Gamma^\gamma{}_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta)r_\gamma+b_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta{}n$. 法向系数是 $b_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta$, 恰是法曲率 $k_n=II/I$.

- 四种点型怎么用 $K$ 判断?

$K>0$ 时 $II$ 定号, 为椭圆点; $K<{}0$ 时 $II$ 不定, 为双曲点; $K=0$ 时 $II$ 退化, 为抛物点; 特别地, $b\equiv0$ 的特殊情形叫平点.

- $K$ 与 $H$ 都是常数时, 主曲率怎么样? 推导局部曲面的种类.

$k_{1,2}=H\pm\sqrt{H^2-K}$ 是特征方程 $\lambda^2-2H\lambda+K=0$ 的两根, $K,H$ 都为常数故 $k_1,k_2$ 都是常数; 局部只有平面, 球面, 圆柱面的一部分. 当 $k_{1}$, $k_{2}$ 均为 $0$ 时为平面; 有一个为 $0$ 时为圆柱面; 均不为 $0$ 时为球面.

- 默写平均曲率 $H$, 高斯曲率 $K$ 的定义与特征方程.

$H=\frac{k_1+k_2}{2}=\frac12\operatorname{tr}(g^{-1}b)$, $K=k_1k_2=\det(g^{-1}b)$, 特征方程 $k^2-2Hk+K=0$.

- 默写 Euler 公式.

$k_n(v)=k_1\cos^2\theta+k_2\sin^2\theta$, $\theta$ 为 $v$ 与 $e_1$ 的夹角.

- 利用 Euler 公式说明 $k_1\le{}k_n\le{}k_2$ 与极值位置.

Euler 公式右端是 $k_1,k_2$ 以非负权重, 和为 $1$ 的加权平均, 故 $k_1\le{}k_n\le{}k_2$, 分别在 $\theta=0$ 与 $\theta=\pi/2$ 取到.

- 为什么相切的两条曲线在同一点的法曲率必相同?

设 $u$ 为单位切向量, $k_n=b_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta$, 是切方向 (一条直线) 的函数, 与曲线本身, 走向, 参数化都无关, 相切的两条曲线自然同值.

- 推导图形式的 $K,H$.

依据图形式第一、第二基本形式的系数, $K=\det(g^{-1}b)=\frac{\det(b_{ij})}{\det(g_{ij})}=\frac{f_{xx}f_{yy}-f_{xy}^2}{(1+f_x^2+f_y^2)^2}$. $$ H=\frac12\operatorname{tr}(g^{-1}b)=\frac{g_{22}b_{11}-2g_{12}b_{12}+g_{11}b_{22}}{2(g_{11}g_{22}-g_{12}^2)}=\frac{(1+f_y^2)f_{xx}-2f_xf_yf_{xy}+(1+f_x^2)f_{yy}}{2(1+f_x^2+f_y^2)^{3/2}}. $$

- 什么是曲率线与脐点? 为什么脐点处法曲率与方向无关?

曲率线是每点切向都取主方向的曲线. 脐点是 $k_1=k_2$ 的点. 因为 Euler 公式给 $k_n=k(\cos^2\theta+\sin^2\theta)=k$, 因此法曲率与方向无关.

- 用什么量判断脐点? 为什么非脐点附近 $k_1,k_2$ 光滑?

$k$ 满足 $k^2-\operatorname{tr}(g^{-1}b)k+\det(g^{-1}b)=0$. 使用判别式 $\Delta=(\operatorname{tr}(g^{-1}b))^2-4\det(g^{-1}b)$ 判断脐点: 脐点等价于 $\Delta=0$; 非脐点处 $\Delta>0$, 故光滑.

- 曲率线网和正交网的区别? 曲率线网参数下 $I$ 与 $II$ 长什么样?

曲率线网相较于正交网多控制了一层 $II$. 具体而言, 正交网仅仅限制 $g_{12}=0$, 而曲率线网要求 $g_{12}=b_{12}=0$. 由于曲率线网下 $g_{12}=0$, $b_{\alpha\beta}=\operatorname{diag}(k_1,k_2)$, 则 $I=g_{11}(du^1)^2+g_{22}(du^2)^2$, $II=b_{11}(du^1)^2+b_{22}(du^2)^2$.

- 双曲点处的渐近方向是什么? 为什么 $K<{}0$ 时恰有两个?

渐近方向是使 $k_n(v)=0$ 的切方向, 即 $Q$ 的零点方向. $K<{}0$ 时 $Q$ 不定, 在 $\mathrm{diag}(k_1,k_2)$ 基下法曲率 $k_n(a)=k_1(a^1)^2+k_2(a^2)^2=0$ 解 $k_1$, $k_2$ 一正一负, 故恰有两个方向.

- 为什么曲面局部总能取到正交参数网?

直观上, 在任意一个曲面上随便画一列光滑曲线族; 在每一点, 切平面里都有一个唯一的和第一族曲线在该点的切向量垂直的直线方向; 把这一族垂直方向连成曲线, 就得到第二族; 两族曲线交叉, 就是正交参数网.

- 结构方程是 $g,b$ 的一阶线性偏微分方程组, 它局部可解的条件是什么?

光滑向量值函数蕴涵求导顺序可交换: $\begin{cases}\partial_\beta\partial_\alpha{}r=\partial_\alpha\partial_\beta{}r,\\\partial_\gamma\partial_\beta{}r_\alpha=\partial_\beta\partial_\gamma{}r_\alpha,\\\partial_\gamma\partial_\beta{}n=\partial_\beta\partial_\gamma{}n.\end{cases}$

- 陈述曲面基本定理.

给定单连通区域上光滑的 $g_{\alpha\beta}$, $b_{\alpha\beta}$, 满足 Gauss-Codazzi 方程, 则存在唯一 (保向等距变换意义下) 的光滑正则曲面以它们为 $I$, $II$.

- 陈述 Riemann 曲率张量 $R_{\alpha\beta\gamma\delta}$ 的定义.

Gauss 方程把含类 $b^{\alpha}{}_{\beta}$ 的项放一侧, 利用 $b^{\alpha}{}_{\beta}=g^{\alpha\sigma}b_{\sigma\beta}$ 提出 $g$ 放在另一侧, 定义 $R_{\alpha\beta\gamma\delta}$ 为 $R_{\alpha\beta\gamma\delta}=b_{\beta\gamma}b_{\alpha\delta}-b_{\beta\delta}b_{\alpha\gamma}$, 因此 $$ R_{\alpha\beta\gamma\delta}=g_{\alpha\varepsilon}(\partial_\delta\Gamma^\varepsilon{}_{\beta\gamma}-\partial_\gamma\Gamma^\varepsilon{}_{\beta\delta}+\Gamma^\tau{}_{\beta\gamma}\Gamma^\varepsilon{}_{\tau\delta}-\Gamma^\tau{}_{\beta\delta}\Gamma^\varepsilon{}_{\tau\gamma}). $$

- 其中哪些是实质条件?

第一组恒成立; 第二组给出 Gauss-Codazzi 方程; 第三组是冗余的.

- 推导 Gauss 方程.

第二, 三组联立, 沿自然标架拆解, 比较切向系数得 Gauss 方程 $$ \partial_\gamma\Gamma^\delta{}_{\alpha\beta}+\Gamma^\varepsilon{}_{\alpha\beta}\Gamma^\delta{}_{\varepsilon\gamma}-b_{\alpha\beta}b^\delta{}_\gamma=\partial_\beta\Gamma^\delta{}_{\alpha\gamma}+\Gamma^\varepsilon{}_{\alpha\gamma}\Gamma^\delta{}_{\varepsilon\beta}-b_{\alpha\gamma}b^\delta{}_\beta. $$

- 推导 Codazzi 方程.

比较同一式的法向系数得 Codazzi 方程 $\partial_\gamma{}b_{\alpha\beta}+\Gamma^\varepsilon{}_{\alpha\beta}b_{\varepsilon\gamma}=\partial_\beta{}b_{\alpha\gamma}+\Gamma^\varepsilon{}_{\alpha\gamma}b_{\varepsilon\beta}$.

- 推导曲率线网下的 Codazzi 方程.

曲率线网下, $g_{12}=b_{12}=0$, $b_{\alpha\alpha}=k_\alpha g_{\alpha\alpha}$. 代入 Codazzi 方程得 $\partial_{2}b_{11}+\Gamma^{2}{}_{11}b_{22}=\Gamma^{1}{}_{12}b_{11}$, $\partial_{1}b_{22}+\Gamma^{1}{}_{22}b_{11}=\Gamma^{2}{}_{12}b_{22}$. 其余情形均为恒等式. 已知正交网下的 Christoffel 第二记号为 $\Gamma^{1}{}_{11}=\frac12g^{11}\partial_{1}g_{11}$, $\Gamma^{1}{}_{12}=\frac12g^{11}\partial_{2}g_{11}$, $\Gamma^{1}{}_{22}=-\frac12g^{11}\partial_{1}g_{22}$, $\Gamma^{2}{}_{11}=-\frac12g^{22}\partial_{2}g_{11}$, $\Gamma^{2}{}_{12}=\frac12g^{22}\partial_{1}g_{22}$, $\Gamma^{2}{}_{22}=\frac12g^{22}\partial_{2}g_{22}$. 则化简得 $2g_{11}(\partial_{2}k_{1})+(k_{1}-k_{2})(\partial_{2}g_{11})=0$, $2g_{22}(\partial_{1}k_{2})+(k_{2}-k_{1})(\partial_{1}g_{22})=0$.

- 为什么它只依赖第一基本形式?

依据 Christoffel 记号, $R_{\alpha\beta\gamma\delta}$ 只依赖第一基本形式.

- 用 $b$ 表示 $R_{1212}$.

$R_{1212}=b_{12}^2-b_{11}b_{22}=-\det(b_{\alpha\beta})$.

- 默写 Gauss 绝妙定理, 说明"绝妙"在哪里.

$K=k_1k_2=\frac{\det{}b}{\det{}g}=-\frac{R_{1212}}{\det{}g}$. 绝妙之处在于 $K$ 只由 $I$ 决定.

- 为什么唯一性要沿道路延拓?

因为 ODE 初值唯一性只能给出局部唯一性. 要得到整个 $D$ 上的唯一, 须用有限段道路覆盖 $D$, 逐段比较, 每段把前一段末端的标架当作新的初值.

- 计算平均曲率 $H$ 为零的旋转面方程.

依据常曲率旋转面一节算出的主曲率 $k_1=\frac{\phi''}{(1+(\phi')^2)^{3/2}}$, $k_2=\frac{\phi'}{t\sqrt{1+(\phi')^2}}$. 则平均曲率 $H=\frac{k_1+k_2}{2}=\frac{t\phi''+\phi'(1+(\phi')^2)}{t(1+(\phi')^2)^{3/2}}=0$, 旋转面方程为 $t\phi''+\phi'(1+(\phi')^2)=0$.

- 什么是曲面族的包络? 其满足什么方程组?

曲面族的包络是与族中每条曲线都相切的曲面. 即相较于曲线的包络集体升维. 单参数曲面族 $F(x,y,z,\alpha)=0$ 的包络满足 $\begin{cases}F(x,y,z,\alpha)=0,\\F_{\alpha}(x,y,z,\alpha)=0,\end{cases}$ 仍然相较于曲线的包络集体升维. 其中, 方程组的解代表从每个 $\alpha$ 对应的曲面族中选出的一条线 (特征线), 满足 1-落在曲面族里, 2-是包络曲面在每个 $\alpha$ 对应的曲面的切线.

- 为什么可展直纹面恰好是这三类?

已知可展直纹面等价于 $(c',l,l')=0$. 若 $l'\wedge{}l=0$, 由 $\langle{}l,l'\rangle\equiv0$ 且 $l\ne0$ (否则母线不存在, 根本不是直纹面) 得 $l'\equiv0$, 是柱面; 若 $l'\wedge{}l\ne0$, 则 $\{l,l',l'\wedge{}l\}$ 成基, 混合积为零则 $c'=\lambda{}l+\mu{}l'$; 为了找到 $c'$ 与 $l$ 的线性关系, 进而像切线面靠拢: 令 $\tilde{c}=c-\mu{}l$ 来代替原来的 $c$, 进而 $\tilde{c}'=(\lambda-\mu')l$: $\tilde{c}'\equiv0$ 时, $\tilde{c}$ 为常数, 代回直纹面参数方程得 $r(t,u)=\tilde{c}+(\mu+u)l$, $\tilde{c}$ 为常数说明 $r$ 为锥面; $\tilde{c}'\not\equiv0$ 时 $l\parallel\tilde{c}'$. 就取 $\tilde{c}$ 为母线的基点, 此时的曲面正是切线面.

- 证明正螺面 $r=(u\cos{}v,u\sin{}v,bv)$ 是极小曲面.

$r_u=(\cos{}v,\sin{}v,0)$, $r_v=(-u\sin{}v,u\cos{}v,b)$ 则 $g_{11}=1$, $g_{12}=0$, $g_{22}=u^2+b^2$; $r_u\wedge{}r_v=(b\sin{}v,-b\cos{}v,u)$, $n=\frac{(b\sin{}v,-b\cos{}v,u)}{\sqrt{b^2+u^2}}$, $r_{uu}=(0,0,0)$, $r_{uv}=(-\sin{}v,\cos{}v,0)$, $r_{vv}=(-u\cos{}v,-u\sin{}v,0)$; $b_{11}=b_{22}=0$, $b_{12}=-\frac{b}{\sqrt{b^2+u^2}}$. 因此 $H=\frac{g_{22}b_{11}-2g_{12}b_{12}+g_{11}b_{22}}{g_{11}g_{22}-g_{12}^2}=0$, 是极小曲面.

- 该方程的母线是什么曲线?

研究母线即解该方程. 首先降阶. 令 $p=\phi'$, 则方程为 $t\frac{dp}{dt}+p(1+p^2)=0$. 分离变量得 $-\frac{dt}{t}=\frac{dp}{p(1+p^2)}=\frac{dp}{p}-\frac{pdp}{1+p^2}$. 两侧积分得 $\frac{p}{\sqrt{1+p^2}}=\pm\frac{\mathrm{const}}{t}$. 不妨先讨论正分支, 负分支同理. $$ \phi=\int{}pdt=\int\frac{\mathrm{const}}{\sqrt{t^2-\mathrm{const}^2}}dt=\mathrm{const}\operatorname{arccosh}\frac{t}{\mathrm{const}}+\mathrm{const}', $$ 吸收常数得 $\phi=a\operatorname{arccosh}\frac{t}{a}$, 即 $t=a\cosh\frac{\phi}{a}$, $r(\phi)=(a\cosh\frac{\phi}{a},\phi)$, 这正是悬链线.

- 特征线与包络有什么关系?

包络正是随 $\alpha$ 变动的特征线扫出的曲面.

- 单参数平面族的参数方程是什么?

平面的一般方程为 $Ax+By+Cz+D=0$. 其内积的形式为 $\langle{}p,x\rangle+q=0$, 其中 $p=(A,B,C)$, $x=(x,y,z)$. 单参数平面族意味着一族平面的所有参数同时受一个参数 (不妨设为 $\alpha$) 控制, 即 $\langle{}p(\alpha),x\rangle+q(\alpha)=0$.

- 单参数平面族的包络方程怎么写?

单参数平面族的包络需满足方程组 $\begin{cases}\langle{}p(\alpha),x\rangle+q(\alpha)=0,\\\langle{}p'(\alpha),x\rangle+q'(\alpha)=0.\end{cases}$

- 陈述全脐曲面的分类.

平面或球面的一部分.

- 以 $x^3Ox^2$ 上的曲线 $c(t)=(x^2(t),x^3(t))$ 为母线, 则绕 $Ox^3$ 旋转, 旋转角记作 $\theta$. 该旋转面的参数方程是什么? 为什么是这样?

$r(t,\theta)=(x^2(t)\cos\theta,x^2(t)\sin\theta,x^3(t))$. 母线绕竖轴旋转时, 到竖轴的距离不变, 但会均摊到 $x^1$, $x^2$ 两个方向, 因此需要各自投影为 $\cos\theta$, $\sin\theta$; 而高度是始终不变的, 因此恒等于 $x^3(t)$.

- 常 Gauss 曲率的旋转面, 母线满足什么方程?

设母线为 $(t,\phi(t))$, 则其绕 $\phi$ 轴旋转, 方程为 $r(t,\theta)=(t\cos\theta,t\sin\theta,\phi(t))$. 则 $r_t=(\cos\theta,\sin\theta,\phi')$, $r_\theta=(-t\sin\theta,t\cos\theta,0)$, 进而 $g_{11}=1+(\phi')^2$, $g_{12}=g_{21}=0$, $g_{22}=t^2$; 继续计算 $n=\frac{r_t\wedge{}r_\theta}{|r_t\wedge{}r_\theta|}=\frac{(-\phi't\cos\theta,-\phi't\sin\theta,t)}{t\sqrt{1+(\phi')^2}}$, $r_{tt}=(0,0,\phi'')$, $r_{\theta\theta}=(-t\cos\theta,-t\sin\theta,0)$, $r_{t\theta}=r_{\theta{}t}=(-\sin\theta,\cos\theta,0)$, 进而 $b_{11}=\frac{\phi''}{\sqrt{1+(\phi')^2}}$, $b_{12}=b_{21}=0$, $b_{22}=\frac{\phi't}{\sqrt{1+(\phi')^2}}$. 因此 $k_\alpha=\frac{b_{\alpha\alpha}}{g_{\alpha\alpha}}$, 进而 $k_1=\frac{\phi''}{(1+(\phi')^2)^{3/2}}$, $k_2=\frac{\phi'}{t\sqrt{1+(\phi')^2}}$. 由于 Gauss 曲率为常值, 则 $K=k_1k_2=\frac{\phi'\phi''}{t(1+(\phi')^2)^2}$, 得母线方程 $\phi'\phi''=Kt(1+(\phi')^2)^2$.

- 直纹面的定义? 其参数方程? 参数方程中各参数的含义?

由一族直线扫出来的曲面称为直纹面. 参数方程为 $r(t,u)=c(t)+ul(t)$. 其中, 固定 $t$, 跑遍 $u$, 扫出来的线叫作母线; 再遍历 $t$, 由母线扫出来的曲面叫作直纹面. 在母线 $c+ul$ 中, $l$ 为母线的方向向量, $c$ 为母线上选取的一个基点.

- 直纹面的柱面, 锥面, 切线面怎么用 $c,l$ 区分?

柱面由方向始终不变的母线扫出, 因此 $l$ 是常向量, 这样扫出来的母线方向向量恒定, 就是直线; 锥面由母线绕恒定一点扫出, 因此 $c$ 是常向量, 这样母线扫出来的曲面恒定过该点, 就是锥面; 切线面由脊线 $c(t)$ (即所有母线的基点连成的曲线) 上的切向量 $l(t)=c'(t)$ 延长作为母线的延伸方向后, 沿脊线上的每一点 (每个基点) 扫出. 由于变换参数仍不影响成立, 因此 $c$ 与 $l$ 的关系可拓展为 $l(t)\parallel{}c'(t)$.

- 可展曲面就是可展直纹面? 可展曲面的等价说法:

...Gauss 曲率? ...包络? ...切平面? 进而 ... 混合积? ...等距?

可展曲面就是可展直纹面, 以下等价: Gauss 曲率 $K=0$; 平面族的包络. 这是因为使用直线 (即母线) 把平面粘起来, 这正好构成了可展直纹面; 沿每一条直母线, 切平面不变. 即固定 $t$, 遍历 $u$ 时, 两个切向量 $r_u=l$, $r_t=c'+ul'$ 张成的切平面不变. 这是显然的, 因为 $r_u$, $r_t$ 自己全程都不变. 进而混合积 $(c',l,l')=0$. 即 $c'$ 在固定 $t$, 遍历 $u$ 时始终与 $l\wedge{}l'$ 共平面, 由于 $c'$, $l$, $l'$ 此时都是常向量, 故显然成立. 局部等距于平面. $K\equiv0$ 意味着 $I=dx^2+dy^2$, 即局部与平面等距.

- 默写直纹极小曲面的种类.

直纹极小只有平面与正螺面.

- 推导 $I,II$ 系数全为常数的曲面的种类.

全常数故 $\Gamma=0$. 代入 Gauss 方程得 $b_{\alpha\beta}b_{\gamma\delta}=b_{\alpha\delta}b_{\beta\gamma}$. 即 $\det{}b=0$, 进而 $K=0$. $b\equiv0$ 为平面; $\operatorname{rank}B=1$ 时, 标准型为 $\begin{bmatrix}1&0\\0&0\end{bmatrix}$. 对于 $1$ 的主方向, 法曲率为常数 $1$, 此为圆; $0$ 的主方向, 法曲率为 $0$, 此为直线. 组合得圆柱面.

- 怎么化成可积形式?

已知 $(\frac{1}{1+(\phi')^2})'=-\frac{2\phi'\phi''}{(1+(\phi')^2)^2}=-2Kt$, 则两侧积分得 $\frac{1}{1+(\phi')^2}=-Kt^2+\mathrm{const}$.

- $K=0,1,-1$ 时各是什么曲面, 母线是什么曲线?

$K=0$ 时, $\phi'\phi''=0$, 母线为直线, 得旋转可展曲面 (平面, 圆柱面, 圆锥面); $K=1$ 时, $\phi=\pm\int\sqrt{\frac{t^2+(1-\mathrm{const})}{\mathrm{const}-t^2}}$, 这是椭圆形积分无闭式解. 因此需令 $\mathrm{const}=1$, 则可积分得 $\phi=\pm\sqrt{1-t^2}$, 即母线是半径 $1$ 的半圆弧, 旋转后得球面; $K=-1$ 时, $\phi=\pm\int\sqrt{\frac{-t^2+(1-\mathrm{const})}{\mathrm{const}+t^2}}$ 依旧是椭圆形积分, 因此需令 $\mathrm{const}=0$, 则可积分得 $\varphi=\ln\frac{1+\sqrt{1-t^2}}{t}-\sqrt{1-t^2}$, 母线是曳物线, 得伪球面.

- 伪球面的面积与体积是多少?

伪球面上 $1+\varphi'^2=\frac1{t^2}$, 说明 $t\in(0,1]$. 面积元 $d\mathrm{Area}=\sqrt{g_{11}g_{22}-g_{12}^2}dtd\theta$ $=t\sqrt{1+\varphi'^2}dtd\theta=dtd\theta$, 故 $$ \mathrm{Area}=\iint{}d\mathrm{Area}=\int_{\theta=0}^{2\pi}\int_{t=0}^{1}dtd\theta=2\pi; $$ 体积用柱壳 $V=2\pi\int_0^1t\varphi{}dt$, 其中 $\int_0^1t\ln\frac{1+\sqrt{1-t^2}}{t}dt=\frac12$, $\int_0^1t\sqrt{1-t^2}dt=\frac13$, 得 $V=\frac\pi3$.

- 证明全脐即 $b_{\alpha\beta}=kg_{\alpha\beta}$.

已知 $W(e_1)=k_1e_1$, $W(e_2)=k_2e_2$, 脐点意味着 $k_1=k_2=k$, 则 $k=II/I=\langle{}Wv,v\rangle/\langle{}v,v\rangle=k\langle{}v,v\rangle$, 即 $b_{\alpha\beta}=kg_{\alpha\beta}$.

- 怎样由此走到"$k$ 为常数"?

将 $b_{\alpha\beta}=kg_{\alpha\beta}$ 代入 Codazzi 方程, 依据 $\partial_{\gamma}g_{\alpha\beta}=\Gamma_{\alpha\gamma}^{\epsilon}g_{\epsilon\beta}+\Gamma^{\epsilon}_{\alpha\beta}g_{\epsilon\gamma}$ 得 $(\partial_\gamma{}k)g_{\alpha\beta}=(\partial_\beta{}k)g_{\alpha\gamma}$; 取正交参数 $g_{12}=0$, 令 $(\alpha,\beta,\gamma)=(1,1,2)$ 得 $\partial_2k=0$, 同理 $\partial_1k=0$, 故 $k$ 为常数.

- 最后一步怎么得出平面与球面?

由 Weingarten 式得 $\partial_\beta{}n=-b_{\alpha\beta}g^{\alpha\gamma}r_\gamma=-kr_\beta$. 由 $\partial_\beta{}n=-kr_\beta$ 得 $\partial_\beta(n+kr)=0$, 故 $n+kr=c$ 为常向量; $k=0$ 时 $n$ 常, 得平面; $k\ne0$ 时 $|r-c/k|=1/|k|$, 得球面.

- 计算该旋转面的 $g$.

$r_{t}=((x^2)'\cos\theta,(x^2)'\sin\theta,(x^3)')$, $r_{\theta}=(-x^2\sin\theta,x^2\cos\theta,0)$, 则 $g_{11}=(x^{2'})^2+(x^{3'})^2$, $g_{12}=0$, $g_{22}=(x^2)^2$.

- 计算单位法向 $n$ 与 $b_{\alpha\beta}$.

$n=\frac{r_t\wedge{}r_\theta}{|r_t\wedge{}r_\theta|}=\frac{(-(x^3)'\cos\theta,-(x^3)'\sin\theta,(x^2)')}{\sqrt{((x^2)')^2+((x^3)')^2}}$, $r_{tt}=((x^2)''\cos\theta,(x^2)''\sin\theta,(x^3)'')$, $r_{t\theta}=r_{\theta{}t}=(-(x^2)'\sin\theta,(x^2)'\cos\theta,0)$, $r_{\theta\theta}=(-x^2\cos\theta,-x^2\sin\theta,0)$, 则 $b_{11}=\frac{(x^2)'(x^3)''-(x^3)'(x^2)''}{\sqrt{((x^2)')^2+((x^3)')^2}}$, $b_{12}=b_{21}=0$, $b_{22}=\frac{x^2(x^3)'}{\sqrt{((x^2)')^2+((x^3)')^2}}$.

- 为什么 $t,\theta$ 方向就是主方向?

$g_{12}=b_{12}=0$ 同时成立, 故 $t,\theta$ 方向就是主方向.

- 两个主曲率各是多少?

主曲率 $k_\alpha=\frac{II(v,v)}{I(v,v)}=\frac{b_{\alpha\alpha}}{g_{\alpha\alpha}}$, 则 $k_1=\frac{(x^2)'(x^3)''-(x^3)'(x^2)''}{(((x^2)')^2+((x^3)')^2)^{3/2}}$, $k_2=\frac{(x^3)'}{x^2\sqrt{((x^2)')^2+((x^3)')^2}}$.

- 曲面上曲线的曲率怎么分解?

依据曲面上曲线的二阶分解, 曲率按曲面上的自然标架分解为 $\ddot{c}=(\ddot{u}^{\epsilon}+\Gamma^{\epsilon}{}_{\alpha\beta}\dot{u}^{\alpha}\dot{u}^{\beta})r_{\epsilon}+b_{\alpha\beta}\dot{u}^{\alpha}\dot{u}^{\beta}n$,

- 什么是测地线? 分别推导测地线方程一般形式与正交参数网形式.

测地线是测地曲率 $k_g\equiv0$ 的曲线, 此时测地线的曲率只有法向部分, 这意味着 $\ddot{u}^{\epsilon}+\Gamma^{\epsilon}{}_{\alpha\beta}\dot{u}^{\alpha}\dot{u}^{\beta}\equiv0$. 在正交网下 $g_{12}=g_{21}=0$, 依据正交网下的 Christoffel 第二记号, 代回一般形式方程即得 $$ \begin{cases}\ddot{u}^1+\frac12g^{11}\partial_{1}g_{11}(\dot{u}^1)^2+g^{11}\partial_{2}g_{11}\dot{u}^1\dot{u}^2-\frac12g^{11}\partial_{1}g_{22}(\dot{u}^2)^2\equiv0,\\\ddot{u}^2-\frac12g^{22}\partial_{2}g_{11}(\dot{u}^1)^2+g^{22}\partial_{1}g_{22}\dot{u}^1\dot{u}^2+\frac12g^{22}\partial_{2}g_{22}(\dot{u}^2)^2\equiv0.\end{cases} $$

- 证明 $\sqrt{g_{11}g_{22}}\partial_{\alpha}(\frac{f}{\sqrt{g_{11}g_{22}}})=\partial_{\alpha}f-\frac12f(\frac{\partial_{\alpha}g_{11}}{g_{11}}+\frac{\partial_{\alpha}g_{22}}{g_{22}})$.

$$ \sqrt{g_{11}g_{22}}\partial_{\alpha}(\frac{f}{\sqrt{g_{11}g_{22}}})=\partial_{\alpha}f-f\partial_{\alpha}\ln\sqrt{g_{11}g_{22}}=\partial_{\alpha}f-\frac12f(\frac{\partial_{\alpha}g_{11}}{g_{11}}+\frac{\partial_{\alpha}g_{22}}{g_{22}}). $$

- 什么是渐近线?

$C$ 是渐近线, 等价于其上每一点的切方向都是渐近方向, 定义为 $II(v,v)=0$.

- 证明旋转面的经纬线网就是曲率线网.

旋转面方程为 $r(t,\theta)=(t\cos\theta,t\sin\theta,\phi(t))$, 这就是旋转面的经纬线网: $t$-曲线为经线, $\theta$-曲线为纬线. 依据旋转面的系数, $g_{12}=b_{12}=0$, 因此 $g,b$ 同时对角, 说明旋转面的经纬线网就是曲率线网.

- 为什么 $k_n\equiv0$ 与 $\lang\frac{dn}{ds},v\rang\equiv0$ 等价?

$k_n=\frac{\langle{}Wv,v\rangle}{\langle{}v,v\rangle}=-\frac{\langle\frac{dn}{ds},v\rangle}{\langle{}v,v\rangle}=0$.

- 两曲面沿交线正交时, 测地性与渐近性如何互换?

设曲面 $S_1$, $S_2$ 正交, 交线为 $C$, 设 $t$ 为 $C$ 的单位切向量, $n_1$, $n_2$ 分别为 $S_1$, $S_2$ 的单位法向量, 设 $\{t,n_1,n_2\}$ 构成右手坐标系. 由于 $\dot{t}=k_g(n\wedge{}t)+k_nn$, 则 $\dot{t}=k_{g,1}(n_1\wedge{}t)+k_{n,1}n_1$, $\dot{t}=k_{g,2}(n_2\wedge{}t)+k_{n,2}n_2$ 计算得 $t=k_{n,1}n_1-k_{g,1}n_2$, $t=k_{g,2}n_1+k_{n,2}n_2$, 即 $k_{n,2}=-k_{g,1}$, $k_{g,2}=k_{n,1}$.

- 为什么旋转面的经线是测地线?

依据 Liouville 公式, 由于经线就是 $u^1$ 线, 则此时 $\psi\equiv0$, 故 $\dot\psi\equiv0$, 公式化为 $k_g=-\frac{\partial_\theta{}g_{tt}}{2g_{tt}\sqrt{g_{\theta\theta}}}$. 由于 $t$ 与 $\theta$ 互不影响, 则 $\partial_\theta{}g_{tt}=0$, 故 $k_g=0$, 为测地曲线.

- 半顶角 (母线与旋转轴的夹角) $\pi/6$ 的正圆锥上, 过每点有几条闭测地线, 理由是什么?

一条. 就是将圆锥侧面展开成扇形, 过 (除顶点外) 该点的水平线 (即扇形平面上连接点与它粘合像点的那条直线).

- 为什么它是内蕴对象?

由于测地曲率只由 $I$ 决定, 故其恒为 $0$ 的方程也只由 $I$ 决定, 是内蕴对象.

- 推导 Liouville 公式.

在正交参数网内, Liouville 公式定义在将 $r(u^1,u^2)$ 单位化后的正交标架 $r(e_1,e_2)$ 上, 其中 $e_\alpha=\frac{r_\alpha}{\sqrt{g_{\alpha\alpha}}}$. 再定义 $n=e_1\wedge{}e_2$, 则 $\{e_1,e_2,n\}$ 组成新标架. 设曲面上曲线的切向量 $t$ 可做如下分解: 令 $\theta$ 为切方向与 $u^1$ 的夹角, 则 $t=\cos\theta{}e_1+\sin\theta{}e_2$. 则 $n\wedge{}t=-\sin\theta{}e_1+\cos\theta{}e_2$. 则曲率 $$ \dot{t}=-\sin\theta\dot{\theta}e_1+\cos\theta\dot{e}_1+\cos\theta\dot{\theta}e_2+\sin\theta\dot{e_2}. $$ 由于曲率可被拆分为 $\dot{t}=k_g(n\wedge{}t)+k_nn$, 则 $\dot{t}=\langle\dot{t},n\wedge{}t\rangle(n\wedge{}t)+\langle\dot{t},n\rangle{}n$. 在 $\langle{}e_1,e_2\rangle=0$ 两侧求导: $\langle{}\dot{e}_1,e_2\rangle+\langle{}e_1,\dot{e}_2\rangle=0$ 因此 $k_g=\langle\dot{t},n\wedge{}t\rangle=\dot{\theta}+\langle\dot{e}_1,e_2\rangle$. 而 $$ \langle\dot{e}_1,e_2\rangle=\frac{1}{\sqrt{g_{11}g_{22}}}(\langle{}r_{11},r_2\rangle\dot{u}^1+\langle{}r_{12},r_2\rangle\dot{u}^2), $$ 依据第一类 Christoffel 记号, $$ \langle{}r_{\alpha\beta},r_{\gamma}\rangle=\Gamma_{\alpha\beta\gamma}=\frac12(\partial_{\alpha}g_{\beta\gamma}+\partial_{\beta}g_{\alpha\gamma}-\partial_{\gamma}g_{\alpha\beta}), $$ $\langle{}r_{11},r_2\rangle=-\frac12\partial_2g_{11}$, $\langle{}r_{12},r_2\rangle=\frac12\partial_1g_{22}$. 由于 $t=\cos\theta{}e_1+\sin\theta{}e_2$, 另一方面, $t=\frac{dr}{ds}=r_1\dot{u}^1+r_2\dot{u}^2$, 则 $$ t=\sqrt{g_{11}}\dot{u}^1\frac{r_1}{\sqrt{g_{11}}}+\sqrt{g_{22}}\dot{u}^2\frac{r_2}{\sqrt{g_{22}}}=\sqrt{g_{11}}\dot{u}^1e_1+\sqrt{g_{22}}\dot{u}^2e_2. $$ 因此 $\sqrt{g_{11}}\dot{u}^1=\cos\theta$, $\sqrt{g_{22}}\dot{u}^2=\sin\theta$. 综上, $k_g=\dot{\theta}-\frac{\partial_2g_{11}}{2g_{11}\sqrt{g_{22}}}\cos\theta+\frac{\partial_1g_{22}}{2g_{22}\sqrt{g_{11}}}\sin\theta$ 即为 Liouville 公式.

- 默写并证明正交参数网下的 Gauss 曲率公式.

$$ K=-\frac1{2\sqrt{g_{11}g_{22}}}(\partial_{1}(\frac{\partial_1g_{22}}{\sqrt{g_{11}g_{22}}})+\partial_{2}(\frac{\partial_{2}g_{11}}{\sqrt{g_{11}g_{22}}})). $$ 已知 Gauss 绝妙定理 $K=-\frac{R_{1212}}{\det{}g}$ 且正交网下 $g_{12}=0$. 依据 Gauss 方程的低指标形式取分量 $(1,2,1,2)$, 得 $$ R_{1212}=g_{11}(\partial_2\Gamma^1{}_{12}-\partial_1\Gamma^1{}_{22}+\Gamma^\tau{}_{12}\Gamma^1{}_{\tau2}-\Gamma^\tau{}_{22}\Gamma^1{}_{\tau1}). $$ 依据正交网下的 Christoffel 第二记号代入得: $$ R_{1212}=\frac12(g_{11}\partial_2(\frac{\partial_{2}g_{11}}{g_{11}})+g_{11}\partial_{1}(\frac{\partial_{1}g_{22}}{g_{11}})+\frac12\frac{(\partial_{2}g_{11})^{2}}{g_{11}}$ $-\frac12\frac{(\partial_{1}g_{22})^2}{g_{22}}+\frac12\frac{\partial_{1}g_{22}\partial_{1}g_{11}}{g_{11}}-\frac12\frac{\partial_{2}g_{22}\partial_{2}g_{11}}{g_{22}}). $$ 继续计算二阶导得: $$ R_{1212}=\frac12(\partial_1^2g_{22}+\partial_2^2g_{11}-\frac12\frac{\partial_1g_{22}\partial_1g_{11}}{g_{11}}-\frac12\frac{(\partial_1g_{22})^2}{g_{22}}-\frac12\frac{\partial_2g_{11}\partial_2g_{22}}{g_{22}}-\frac12\frac{(\partial_2g_{11})^2}{g_{11}}). $$ 依据 6.3.2 的恰当性恒等式, 则 $$ R_{1212}=\frac12\sqrt{g_{11}g_{22}}(\partial_{1}(\frac{\partial_1g_{22}}{\sqrt{g_{11}g_{22}}})+\partial_{2}(\frac{\partial_{2}g_{11}}{\sqrt{g_{11}g_{22}}})), $$ 进而 $$ K=-\frac{R_{1212}}{g_{11}g_{22}}=-\frac1{2\sqrt{g_{11}g_{22}}}(\partial_{1}(\frac{\partial_1g_{22}}{\sqrt{g_{11}g_{22}}})+\partial_{2}(\frac{\partial_{2}g_{11}}{\sqrt{g_{11}g_{22}}})). $$

- 默写局部 Gauss-Bonnet 公式, 并说明每一项的含义.

$\iint_DKdA+\int_{\partial{}D}k_gds+\sum_i\alpha_i=2\pi$, 其中 $D$ 单连通, 边界取正向 (区域在左), 拐角外有顶点. $\iint_DKdA$ 衡量区域 $D$ 本身的内在弯曲总量; $\int_{\partial{}D}k_gds$ 描述曲线在曲面内部偏离测地线的程度; $\sum_i\alpha_i$ 累计沿正向走过顶点时, 切方向转过的角度.

- 用它算单位球面上二面角为 $\theta$ 的二角形面积.

单位球面上为 $\theta$ 的二面角, 高斯曲率为 $1$, 因此 $\int_DKdA=\operatorname{Area}(D)$. 其边界是两条大圆, 故 $\int_{\partial{}D}k_gds\equiv0$; 每个顶点内角都是 $\theta$, 故 $\sum_i\alpha_i=2\pi-2\theta$. 依据局部 Gauss-Bonnet 公式, $\operatorname{Area}(D)=2\theta$.

- 算内角为 $\beta_1,\dots,\beta_s$ 的球面多边形面积, 说明角超这个名字的来由.

内角为 $\beta_1,\dots,\beta_s$ 的球面多边形, 高斯曲率为 $1$, 因此 $\iint_DKdA=\operatorname{Area}(D)$. 其边界均是大圆, 故 $\int_{\partial{}D}k_gds\equiv0$; 每个顶点内角分别是 $\beta_1,\dots,\beta_s$, 故 $\sum_i\alpha_i=\sum_i(\pi-\beta_i)$. 依据局部 Gauss-Bonnet 公式, $\operatorname{Area}(D)=\sum_{i=1}^{s}\beta_{i}-(s-2)\pi$. $\sum_{i=1}^{s}\beta_{i}+(2-s)\pi$ 被称作角超. 因为平面内该多边形的内角和为 $(s-2)\pi$, 求球面上内角和与平面上内角和的差值正好是其在球面上的面积, 因此叫角超. 直观理解是 "(球面上)内角和 (相较于平面内) 超出的部分 (就是面积)"

- 什么是测地曲率? 什么是法曲率?

虽然曲面上的曲线的曲率可分解为测地部分和法向部分, 但 $r_\epsilon$ 即不是单位向量, 也不与 $\{t,n\}$ 均正交. 因此将其标准化: $\{t,n\wedge{}t,n\}$ 即可, 在这个标准标架上便可以定义测地曲率和法曲率: $\ddot{c}=\dot{t}=k_g(n\wedge{}t)+k_nn$. 其中 $k_g$ 为测地曲率, $k_n$ 为法曲率.

- 为什么 $\kappa^2=k_g^2+k_n^2$?

依据勾股定理, $\dot{t}=k_g(n\wedge{}t)+k_nn$ 两侧平方得 $\kappa^2=k_g^2+k_n^2$.

- 两个分量的几何分工是什么?

$k_g$ 用于描述曲率在切平面内的分量, 只由 $I$ 决定; $k_n$ 用于描述曲率垂直于切平面分量, 由 $II/I$ 决定.

- 默写曲面&nbsp;$S$ 与 $\tilde{S}$&nbsp;间的一一对应的映射 $\sigma$ 的表示式.

这里的 $\sigma$ 代表曲面 $S$ 与 $\tilde{S}$ 的一一对应. 表示式为 $\sigma(r(u,v))=\tilde{r}(\tilde{u}(u,v),\tilde{v}(u,v))$.

- 等距的判别式是什么?

$\sigma^*\tilde{I}=I$.

- 圆锥面 $r=(u\cos{}v,u\sin{}v,hu)$ 与平面扇形的等距映射怎么写?

圆锥面 $r=(u\cos{}v,u\sin{}v,hu)$: $r_u=(\cos{}v,\sin{}v,h)$, $r_v=(-u\sin{}v,u\cos{}v,0)$, 则 $g_{11}=h^2+1$, $g_{12}=g_{21}=0$, $g_{22}=u^2$, $I=(h^2+1)du^2+u^2dv^2$. 平面 $r=(\tilde{u}\cos\tilde{v},\tilde{u}\sin\tilde{v},0)$: $r_{\tilde{u}}=(\cos\tilde{v},\sin\tilde{v},0)$, $r_{\tilde{v}}=(-\tilde{u}\sin\tilde{v},\tilde{u}\cos\tilde{v},0)$, 则 $g_{11}=1$, $g_{12}=g_{21}=0$, $g_{22}=\tilde{u}^2$, $I=d\tilde{u}^2+\tilde{u}^2d\tilde{v}^2$. 因此取 $\tilde{u}=\sqrt{1+h^2}u$, $\tilde{v}=\frac{v}{\sqrt{1+h^2}}$, 代入得 $\sigma^*\tilde{I}=I$.

- 默写等温参数存在定理.

设曲面 $r(u,v)\in\mathbb{R}^3$ 是光滑, 定向, 正则的曲面片, 则在其上每一点的充分小的邻域内, 一定可以取到局部参数 $(x,y)$, 使得其 $I$ 可化为 $I=\lambda^2(x,y)(dx^2+dy^2)$.

- 回忆: 什么是 $T_pM$? 什么是 $T_p^*M$?

$T_pM$ 是流形 (局部 $\mathbb{R}^n$) $M$ 上点 $p$ 的切向量张成的空间; $T_p^*M$ 是 $T_pM$ 的对偶空间, 是 $T_pM$ 上全体 (有界) 线性泛函 $\omega:T_pM\to\mathbb{R}$ 全体.

- 什么是切映射 $\sigma_*$?

先存在一个 $\sigma$ 作为曲面 $S$ 与 $\tilde{S}$ 的一一对应; 切映射 $\sigma_*$ 是把 $S$ 上点 $p$ 的切向量 $T_pS$ 送到 $\tilde{S}$ 上点 $\sigma(p)$ 的切向量 $T_{\sigma(p)}\tilde{S}$ 的映射.

- 什么是自然标架? 什么是自然基?

自然标架是直接使用参数曲面 $r(u,v)$ 的参数 $r_{u}$, $r_{v}$ 与 $n=r_{u}\wedge{}r_{v}$ 作为空间的标架 $\{r_{u},r_{v},n\}$; 自然基是 $\{r_{u},r_{v}\}$. 它是切平面 $T_pS$ 的一组基.

- 切映射 $\sigma_*$ 在自然基下的矩阵是什么?

在 $\sigma(r(u,v))=\tilde{r}(\tilde{u}(u,v),\tilde{v}(u,v))$ 两侧分别对 $u$, $v$ 求导: $\sigma_*(r_{u})=\tilde{r}_{\tilde{u}}\tilde{u}_{u}+\tilde{r}_{\tilde{v}}\tilde{v}_{u}$, $\sigma_*(r_{v})=\tilde{r}_{\tilde{u}}\tilde{u}_{v}+\tilde{r}_{\tilde{v}}\tilde{v}_{v}$, 其关系为 $\begin{bmatrix}\sigma_*(r_u)\\\sigma_*(r_v)\end{bmatrix}=\begin{bmatrix}\tilde{u}_u&\tilde{u}_v\\\tilde{v}_u&\tilde{v}_v\end{bmatrix}\begin{bmatrix}\tilde{r}_{\tilde{u}}\\\tilde{r}_{\tilde{v}}\end{bmatrix}$，故矩阵 (即 Jacobi 矩阵) 为 $J:=\begin{bmatrix}\tilde{u}_u&\tilde{u}_v\\\tilde{v}_u&\tilde{v}_v\end{bmatrix}$.

- 拉回 $\sigma^*\tilde{I}$ 是什么? 其矩阵式是什么? 其三个分量式是什么?

设光滑映射 $\sigma:S\to\tilde{S}$, $\tilde{I}$ 是 $\tilde{S}$ 的第一基本形式, 则拉回 $\sigma^*\tilde{I}:T_pS\times{}T_pS\to\mathbb{R}$ 定义为 $\sigma^*\tilde{I}(a,b):=\tilde{I}(\sigma_*(a),\sigma_*(b))$, 其中 $a$, $b$ 为任意两个切向量. 由于 $I(a,b)=g_{\alpha\beta}a^\alpha{}b^\beta$, $\tilde{I}(\tilde{a},\tilde{b})=\tilde{g}_{ij}\tilde{a}^i\tilde{b}^j$, 定义 $J=(J^i_\alpha)$, 则 $$ \sigma^*\tilde{I}(a,b)=\tilde{g}_{ij}(\sigma_*(a))^i(\sigma_*(b))^j=\tilde{g}_{ij}J^{i}_{\alpha}a^\alpha{}J^{j}_{\beta}b^\beta $$ 定义 $a=(a^1,a^2)^\top$, $b=(b^1,b^2)^\top$, $J=\begin{bmatrix}\tilde{u}_u&\tilde{u}_v\\\tilde{v}_u&\tilde{v}_v\end{bmatrix}$, $g=\begin{bmatrix}g_{11}&g_{12}\\g_{21}&g_{22}\end{bmatrix}$, 则矩阵式为 $$ \sigma^*\tilde{g}=J^\top\tilde{g}J=\begin{bmatrix}\tilde{u}_u&\tilde{v}_u\\\tilde{u}_v&\tilde{v}_v\end{bmatrix}\begin{bmatrix}\tilde{g}_{11}&\tilde{g}_{12}\\\tilde{g}_{21}&\tilde{g}_{22}\end{bmatrix}\begin{bmatrix}\tilde{u}_u&\tilde{u}_v\\\tilde{v}_u&\tilde{v}_v\end{bmatrix}. $$ 则三个分量式为 $$ (\sigma^*\tilde{g})_{11}=\tilde{g}_{11}\tilde{u}_u^2+2\tilde{g}_{12}\tilde{u}_u\tilde{v}_u+\tilde{g}_{22}\tilde{v}_u^2, $$ $$ (\sigma^*\tilde{g})_{12}=(\sigma^*\tilde{g})_{21}=\tilde{g}_{11}\tilde{u}_u\tilde{u}_v+\tilde{g}_{12}(\tilde{u}_u\tilde{v}_v+\tilde{u}_v\tilde{v}_u)+\tilde{g}_{22}\tilde{u}_v\tilde{v}_u, $$ $$ (\sigma^*\tilde{g})_{22}=\tilde{g}_{11}\tilde{u}_v^2+2\tilde{g}_{12}\tilde{u}_v\tilde{v}_v+\tilde{g}_{22}\tilde{v}_v^2. $$

- 什么是切向量? 什么是余切向量?

切向量 $X\in{}T_pM$ 是作用在光滑函数上的方向导数; 余切向量 $\omega\in{}T_p^*M$ 是映射 $\omega:T_pM\to\mathbb{R}$.

- 默写张量的定义.

张量在坐标变换时按张量变换法则变换. 张量变换法则: $\tilde{T}_{\alpha\beta}=T_{\epsilon\tau}\frac{\partial{}u^{\epsilon}}{\partial\tilde{u}^{\alpha}}\frac{\partial{}u^{\tau}}{\partial\tilde{u}^{\beta}}$. 即其并不依赖于坐标的变化而变化.

- 张量的分类.

张量的描述语法是 "$(k,l)$ 型 XX 张量". 其中的 XX 有三种: 协变型张量意味着其自变量全是余切向量; 逆变型张量意味着其自变量全是切向量; 否则称其为混合张量. 其中的 $(k,l)$ 型意味着: 自变量中有 $k$ 个切变量 (用上标), $l$ 个余切向量 (用下标).

- 为什么 $g$ 是张量? 它是什么张量?

已知 $I(a,b)=g(a,b)=g_{\alpha\beta}a^\alpha{}b^\beta$. 验证其是否是张量即对其换元: $(u^1,u^2)\to(\tilde{u}^1,\tilde{u}^2)$: 换元意味着 $u=u(\tilde{u},\tilde{v})$, $v=v(\tilde{u},\tilde{v})$, 则新矩阵式为 $\tilde{I}=\begin{bmatrix}d\tilde{u}^1&d\tilde{u}^2\end{bmatrix}\tilde{g}\begin{bmatrix}d\tilde{u}^1\\d\tilde{u}^2\end{bmatrix}$, 其中 $\tilde{g}=J^\top{}gJ$, $J=(J^i_\alpha)=\frac{\partial{}u^i}{\partial\tilde{u}^\alpha}$, 则 $\tilde{g}_{ij}=g_{\alpha\beta}\frac{\partial{}u^\alpha}{\partial\tilde{u}^i}\frac{\partial{}u^\beta}{\partial\tilde{u}^j}$. 即 $g$ 是张量. 具体地, 对于 $g(a,b)=g_{\alpha\beta}a^\alpha{}b^\beta$, $a^\alpha=du^\alpha(a)$ 是坐标函数 $u^\alpha$ 沿切向量 $a$ 方向上的导数值, 映射 $du^\alpha:T_pM\to\mathbb{R}$ 因此是余切向量, $b^\beta$ 同理. $g(a,b)$ 的映射版本为 $g=g_{\alpha\beta}du^\alpha\otimes{}du^\beta$, 因此是 $(0,2)$ 协变张量.

- 为什么 $\Gamma$ 不是张量?

$\Gamma^{\gamma}{}_{\alpha\beta}$ 来自 Gauss 公式: $\partial_{\alpha}r_{\beta}=r_{\alpha\beta}=\Gamma^{\gamma}{}_{\alpha\beta}r_{\gamma}+b_{\alpha\beta}n$. 设换元为 $(u^1,u^2)\to(\tilde{u}^1,\tilde{u}^2)$, 由链式法则 $\tilde{r}_\alpha=r_\epsilon\frac{\partial{}u^\epsilon}{\partial\tilde{u}^\alpha}$, $\partial_\alpha\tilde{r}_\beta=r_{\epsilon\tau}\frac{\partial{}u^\epsilon}{\partial\tilde{u}^\alpha}\frac{\partial{}u^\tau}{\partial\tilde{u}^\beta}+r_\epsilon\frac{\partial^2u^\epsilon}{\partial\tilde{u}^\alpha\partial\tilde{u}^\beta}$. 代入 $r_{\epsilon\tau}=\Gamma^\mu_{\epsilon\tau}r_\mu+b_{\epsilon\tau}n$, 得 $\partial_\alpha\tilde{r}_\beta=(\Gamma^\mu_{\epsilon\tau}\frac{\partial{}u^\epsilon}{\partial\tilde{u}^\alpha}\frac{\partial{}u^\tau}{\partial\tilde{u}^\beta}+\frac{\partial^2u^\mu}{\partial\tilde{u}^\alpha\partial\tilde{u}^\beta})r_\mu+b_{\epsilon\tau}\frac{\partial{}u^\epsilon}{\partial\tilde{u}^\alpha}\frac{\partial{}u^\tau}{\partial\tilde{u}^\beta}n$. 另一方面, $\partial_{\alpha}\tilde{r}_{\beta}=\tilde{r}_{\alpha\beta}=\tilde{\Gamma}^{\gamma}{}_{\alpha\beta}\tilde{r}_{\gamma}+\tilde{b}_{\alpha\beta}\tilde{n}$, 对比 $r_\mu$ 的系数并乘逆矩阵 $\frac{\partial\tilde{u}^\gamma}{\partial{}u^\mu}$, 可得 $\tilde{\Gamma}^{\gamma}{}_{\alpha\beta}=\frac{\partial\tilde{u}^\gamma}{\partial{}u^\mu}(\Gamma^\mu_{\epsilon\tau}\frac{\partial{}u^\epsilon}{\partial\tilde{u}^\alpha}\frac{\partial{}u^\tau}{\partial\tilde{u}^\beta}+\frac{\partial^2u^\mu}{\partial\tilde{u}^\alpha\partial\tilde{u}^\beta})$. 发现其多了 $\frac{\partial^2u^\mu}{\partial\tilde{u}^\alpha\partial\tilde{u}^\beta}$, 故不是张量.

- 什么是球极投影 (北极)?

在单位球面 $x^2+y^2+z^2=1$ 上, 连接北极点 $N=(0,0,1)$ 与球面上一点 $P=(x,y,z)$ ($\ne{}N$) 的直线与平面 $z=0$ 的交点 $(u,v,0)$ 就是球极投影 (北极).

- 计算球极投影 (北极) 及其逆映射的参数方程.

过点 $N$, $P$ 的直线方程为 $$ L(t)=N+t(P-N)=(tx,ty,1+t(z-1)). $$ 其与 $z=0$ 的交点 $(u,v,0)$ 满足 $tx=u$, $ty=v$, $1+t(z-1)=0$, 则 $t=\frac1{1-z}$, 代回即得交点坐标 $(u,v,0)=(\frac{x}{1-z},\frac{y}{1-z},0)$. 综上, 球极投影 (北极) $\pi:S^2\setminus\{0,0,1\}\to\mathbb{R}^2$ 的参数方程为 $\pi(x,y,z)=(\frac{x}{1-z},\frac{y}{1-z},0)$, 其中 $x^2+y^2+z^2=1$. 其逆映射 $r:\mathbb{R}^2\to{}S^2\setminus\{0,0,1\}$ 的参数方程为 $$ r(u,v,0)=(\frac{2u}{u^2+v^2+1},\frac{2v}{u^2+v^2+1},\frac{u^2+v^2-1}{u^2+v^2+1}). $$

- 计算球极投影 (南极) 的参数方程.

过点 $S$, $P$ 的直线方程为 $$ L(t)=S+t(P-S)=(tx,ty,1+t(z+1)). $$ 其与 $z=0$ 的交点 $(u,v,0)$ 满足 $tx=u$, $ty=v$, $1+t(z+1)=0$, 则 $t=\frac1{1+z}$, 代回即得交点坐标 $(u,v,0)=(\frac{x}{1+z},\frac{y}{1+z},0)$. 综上, 球极投影 (南极) $\pi:S^2\setminus\{0,0,-1\}\to\mathbb{R}^2$ 的参数方程为 $\pi(x,y,z)=(\frac{x}{1+z},\frac{y}{1+z},0)$, 其中 $x^2+y^2+z^2=1$.

- 证明球极投影参数下球面第一基本形式拉回到平面是等温参数.

依据球极投影的逆映射, 则 $$ r_u=(\frac{-2u^2+2v^2+2}{(u^2+v^2+1)^2},-\frac{4uv}{(u^2+v^2+1)^2},\frac{4u}{(u^2+v^2+1)^2}), $$ $$ r_v=(-\frac{4uv}{(u^2+v^2+1)^2},\frac{2u^2-2v^2+2}{(u^2+v^2+1)^2},\frac{4v}{(u^2+v^2+1)^2}), $$ 进而 $g_{11}=\frac{4}{(u^2+v^2+1)^2}$, $g_{12}=0$, $g_{22}=\frac{4}{(u^2+v^2+1)^2}$. 因此 $I=\frac{4}{(1+u^2+v^2)^2}(du^2+dv^2)$, 的确是等温参数.

- 什么是图形式参数?

图形式参数把函数图像直接当做第三个分量, 即形如 $r(x,y)=(x,y,f(x,y))$.

- 推导将下半球的球极投影参数映射为图形式参数的坐标变换.

下半球的球极投影参数中 $\frac{u^2+v^2-1}{u^2+v^2+1}<{}0$, 即 $u^2+v^2<{}1$. 令 $x=\frac{2u}{u^2+v^2+1}$, $y=\frac{2v}{u^2+v^2+1}$, 发现 $(u,v)\propto{}(x,y)$; 再令 $\rho^2=u^2+v^2<{}1$ 恒正, $r^2=x^2+y^2$ 恒正, 则 $x=\frac{2u}{1+\rho^2}$, $y=\frac{2v}{1+\rho^2}$, $r^2=\frac{4\rho^2}{(1+\rho^2)^2}$, $r=\frac{2\rho}{1+\rho^2}$ (恒正舍负根). 解方程 $r=\frac{2\rho}{1+\rho^2}$ 解得 $\rho=\frac{1\pm\sqrt{1-r^2}}r$. $\rho<{}1$ 故 $\rho=\frac{1-\sqrt{1-r^2}}r$. 由于 $(u,v)\propto{}(x,y)$, 则 $\frac{(u,v)}{|(u,v)|}=\frac{(x,y)}{|(x,y)|}$, 即 $(u,v)=\frac{\rho}{r}(x,y)$. 代入得 $(u,v)=\frac{1-\sqrt{1-(x^2+y^2)}}{x^2+y^2}(x,y)$.

- 推导等温度量 $I=\rho^2(du^2+dv^2)$ 的 Gauss 曲率 $K$.

由于 $g_{12}=0$, 则此时为正交网, 且由题知 $g_{11}=g_{22}=\rho^2$. 依据正交网下的 Gauss 曲率公式代入得 $K=-\frac{\partial_{11}(\ln\rho)+\partial_{22}(\ln\rho)}{\rho^2}=-\frac{\Delta\ln\rho}{\rho^2}$, 其中 $\Delta{}f=f_{xx}+f_{yy}$ 为 Laplace 算子.

- 为什么等距等价于矩阵逐点相等?

$\sigma^*\tilde{I}(a,b)=I(a,b)$ 意味着任意两个切向量 $a$, $b$ 都要满足, 即矩阵逐点相等.

- 为什么 $\sigma^*\tilde{I}=\lambda^2I$ 是保角的充要条件?

两个切向量 $a$, $b$ 的夹角 $\theta$ 只由 $\cos\theta=\frac{\langle{}a,b\rangle}{|a||b|}$ 决定, 保角则 $\frac{\langle{}a,b\rangle}{|a||b|}=\frac{I(a,b)}{\sqrt{I(a,a)}\sqrt{I(b,b)}}$ 不变. $\sigma^*\tilde{I}(a,b)=\lambda^2I(a,b)$ 意味着 $$ \cos\tilde{\theta}=\frac{\sigma^*\tilde{I}(a,b)}{\sqrt{\sigma^*\tilde{I}(a,a)}\sqrt{\sigma^*\tilde{I}(b,b)}}=\frac{\lambda^2I(a,b)}{\sqrt{\lambda^2I(a,a)}\sqrt{\lambda^2I(b,b)}}=\frac{I(a,b)}{\sqrt{I(a,a)}\sqrt{I(b,b)}}=\cos\theta. $$

- 坐标曲线的夹角用 $g_{11}$, $g_{12}$, $g_{22}$&nbsp;怎么写?

在坐标曲线上, 切向量取 $r_u$, $r_v$, 则 $\cos\theta=\frac{I(r_u,r_v)}{\sqrt{I(r_u,r_u)}\sqrt{I(r_v,r_v)}}=\frac{g_{12}}{\sqrt{g_{11}g_{22}}}$.

- 平面扇形的张角与半径是多少?

扇形的半径: 其正是母线的长度. 而母线切向量的模长为 $\sqrt{g_{11}}=\sqrt{1+h^2}$, 则在 $u$ 参数下的半径为 $\sqrt{1+h^2}u$. 扇形的张角: $v\in[0,2\pi)$, 故 $\tilde{v}\in[0,\frac{2\pi}{\sqrt{1+h^2}})$, 即张角为 $\frac{2\pi}{\sqrt{1+h^2}}$.

- 对于曲面 $r(u^1,u^2)$, 什么是切向量场 $V$? 默写其表达式.

遍历 $p$ 的切平面 $T_pS$, 从每个 $T_pS$ 中取一个向量后形成的向量场. 对于曲面上的每一个 $p=r(u^1,u^2)$, 存在 $V^\alpha$ 将其分解: $V(p)=V^\alpha(u^1,u^2)r_\alpha$.

- 默写抽象第一基本形式. 说明其与曲面第一基本形式的区别.

抽象第一基本形式与曲面第一基本形式在表达式上完全一致: $I(a,b)=g_{\alpha\beta}a^\alpha{}b^\beta$. 区别在于, 曲面第一基本形式需要依据曲面, 是先有 $r(u,v)$, 才有 $g_{\alpha\beta}$; 而抽象第一基本形式直接从 $g_{\alpha\beta}$ 出发, 反过来推导其余的概念. 这就脱离了曲面束缚.

- 任意切向量 $V_0$ 沿闭曲线 $L$ 平行移动一周, 切向量变为 $V_1$, 在这个过程中, 转角是什么?

$V_0$ 到 $V_1$ 在同一个切平面 $T_pS$ 中的定向角 $\Delta\omega$ 即为转角.

- 把 $\frac{d}{dt}V(c(t))$ 拆成切向与法向两部分.

$V(c(t))$ 意味着遍历曲线 $c(t)$ 上的每一点, 各自取一向量形成的向量函数. 因此 $$ \frac{d}{dt}V(c(t))=\frac{d}{dt}(V^\alpha{}r_\alpha)=(V^\alpha)'r_\alpha+(V^\alpha)\frac{d}{dt}r_\alpha. $$ 而 $\frac{d}{dt}r_\alpha=\partial_\beta{}r_\alpha(u^\beta)'$. 依据 Gauss 公式, $$ \frac{d}{dt}V=((V^\varepsilon)'+V^\alpha(u^\beta)'\Gamma^\varepsilon{}_{\alpha\beta})r_\varepsilon+V^\alpha(u^\beta)'b_{\alpha\beta}n. $$

- 什么是协变微分? 如何定义切向量场 $V$ 沿曲线 $c(t)$ 的协变导数 $\nabla_{\dot{c}}V$?

协变微分是一种运算, 满足输入是沿曲线的切向量, 输出仍然是沿曲线的切向量, 始终不出现法向方向的分量. 这就说明, 需要在该微分运算中删去 Gauss 公式沿自然标架分解带来的法向分量. 则定义切向量场 $V$ 沿曲线 $c(t)$ 的协变导数 $\nabla_{\dot{c}}V$ 为 $$ \nabla_{\dot{c}}V=\frac{D}{dt}V=((V^\varepsilon)'+V^\alpha(u^\beta)'\Gamma^\varepsilon{}_{\alpha\beta})r_\varepsilon. $$

- 协变微分的四条公理各说了什么? 那些条件让&nbsp;$\Gamma$ 唯一?

... 第一? ... 第二? ... 相容? ... 挠率?

对于协变微分 $\nabla_WV$, 存在四条公理: 对第一个变元 $C^\infty$ 线性; 对第二个变元满足 Leibniz 法则; 与度量相容, 即 $$ W\langle{}V_1,V_2\rangle=\langle{}\nabla_WV_1,V_2\rangle+\langle{}V_1,\nabla_WV_2\rangle. $$ 这说明协变导数仍然保持在 $\mathbb{R}^3$ 上的内积求导法则. 其成立的根本原因是内积求导时, 法向部分内积本就是 $0$; 挠率为 $0$, 即 $\nabla_{r_\alpha}r_\beta=\nabla_{r_\beta}r_\alpha$. 几何上, 先沿 $u^\alpha$ 移动再沿 $u^\beta$ 移动, 顺序调换结果不变. 因为无扭转, 即无挠率. 度量相容说明 $\Gamma$ 从线性方程中解出; 无挠率说明 $\Gamma_{\alpha\beta}=\Gamma_{\beta\alpha}$. 二者联立, $\Gamma$ 被唯一确定.

- 什么是平行移动? 写出其方程组.

沿曲线 $c(t)$, 向量场 $V(t)$ 平行 (移动) 定义为 $\nabla_{\dot{c}}V=0$. 写成分量则为 $\frac{d}{dt}V^\beta+V^\varepsilon(u^\alpha)'\Gamma^\beta{}_{\alpha\varepsilon}=0$.

- 平行移动保持什么量不变.

依据度量相容性, 设 $V_1$ 与 $V_2$ 沿 $c$ 平行, 则 $\nabla_{\dot{c}}V_1=\nabla_{\dot{c}}V_2=0$. 因此 $\frac{d}{dt}\langle{}V_1,V_2\rangle=0$, 进而 $\cos\theta=\frac{\langle{}V_1,V_2\rangle}{|V_1||V_2|}$ 也恒定, 即保角. 由于 $V_1$, $V_2$ 任意, 直接取 $V=V_1=V_2$, 则 $|V|=\sqrt{\langle{}V,V\rangle}$ 恒定, 即保长度.

- 转角与 $K$ 的关系是什么? 如何直观理解它?

$\Delta\omega=\iint_{D_0}KdA$; 已知 Gauss-Bonnet 公式, 边界光滑则 $$ \iint_{D_0}KdA+\int_0^Lk_gds=\int_0^L\theta'(s)ds=2\pi. $$ 右侧的 $2\pi$ 代表切向量真实转动了 $2\pi$, $\int_0^Lk_gds$ 意味着曲面内部实际的转动量, 因此二者作差即为 "较总转动 $2\pi$ 还差的部分", 即 $\Delta\omega$. 因此 $\Delta\omega=2\pi-\int_0^Lk_gds=\iint_{D_0}KdA$.

- 推导平行移动的转角 $\Delta\omega$, 测地曲率 $k_g$ 与 $b=\lang{}D_{c'}e_1,e_2\rang$ 的关系.

$\{e_1,e_2\}$ 是正交标架. 已知相容性给出 $\partial_s\langle{}u,v\rangle=\langle\nabla_{\dot{c}}u,v\rangle+\langle{}u,\nabla_{\dot{c}}v\rangle$, 则取 $u=v=e_1$ 得 $\langle\nabla_{\dot{c}}e_1,e_1\rangle=0$, 即 $\nabla_{\dot{c}}e_1\perp{}e_1$ 故 $\nabla_{\dot{c}}e_1=\langle{}\nabla_{c'}e_1,e_2\rangle{}e_2=:be_2$. 即 $b=\langle{}\nabla_{c'}e_1,e_2\rangle$ 是从 $e_1$ 向 $e_2$ 的转动速率; 平行向量在内蕴下不动, 故其相对标架的角 $\omega$ 满足 $\omega'=-b$; 切向角 $\theta$ 的变化里除标架转动 $-b$ 外还有曲线自身在曲面内的弯曲, 那一部分恰是 $k_g$, 故 $k_g-b=\theta'$.

- 说明测地线方程等价于 "切向量沿自身平行".

已知测地线方程为 $(u^\beta)''+\Gamma^\beta{}_{\alpha\varepsilon}(u)(u^\alpha)'(u^\varepsilon)'=0$. 依据协变微分定义取 $V=\dot{c}$, 则测地线方程给出 $\nabla_{\dot{c}}\dot{c}=0$, 这意味着切向量沿自身平行.

- 求解正交网 $(u^1,u^2)$ 下的曲线 $u^1=\mathrm{const}$ 是测地线的充要条件. $u^2=\mathrm{const}$ 呢?

已知正交网下 $g_{12}=0$. 依据正交网下的测地线方程, 由于 $u^1=\mathrm{const}$, 则 $\dot{u}^1\equiv0$, $\ddot{u}^1\equiv0$. 代入得 $\begin{cases}-\frac12g^{11}\partial_{1}g_{22}(\dot{u}^2)^2\equiv0,\\\ddot{u}^2+\frac12g^{22}\partial_{2}g_{22}(\dot{u}^2)^2\equiv0.\end{cases}$ 即充要条件是 $\partial_{1}g_{22}\equiv0$. 同理, 曲线 $u^2=\mathrm{const}$ 是测地线的充要条件是 $\partial_{2}g_{11}\equiv0$.

- 什么是测地平行坐标系 $(s,t)$?

任选曲面上一条光滑 $\Gamma(t)$. 令 $s$ 为此测地线从 $\Gamma$ 出发的弧长参数. 在 $\Gamma$ 的每一点, 取曲面切平面里垂直于 $\Gamma$ 的单位切向量, 沿此方向做曲面的测地线. 固定 $t$, 遍历 $s$, 得到测地线, 命名为 $s$-曲线; 固定 $s$, 遍历 $t$, 得到测地平行线, 命名为 $t$-曲线. 这样的参数 $(s,t)$ 叫作测地平行坐标系.

- 什么是测地极坐标?

测地极坐标是法坐标的特例, 它是极形式下的指数法坐标. 曲面 $M$, $P\in{}M$, 考虑指数映射 $\exp_P(w):T_PM\to{}M$. 由于切空间是线性空间, 则存在一组极坐标基 $(s,t)$ 使得 $w=se(t)$. 则在点 $\exp_P(w)$ 处, 定义局部坐标 $r(s,t)=\exp_P(se(t))$. $(s,t)$ 即为以 $P$ 为原点的测地极坐标系.

- 说说为什么测地线局部最短?

在离起点足够近的一小块区域里, 测地线就是曲面上面没有侧向拐弯的路, 它不往旁边绕, 自然就是两点之间最短的那条;

- 设单位球面上大圆为 $c(s)$, 证明 $\ddot{c}=-c$.

已知平面的参数方程为 $\langle{}x,a\rangle=0$, $a$ 为常向量. 大圆是单位圆周与平面的交线, 故大圆满足 $\langle{}c(s),a\rangle=0$ 且 $|c|=1$. 对 $|c|^2=1$ 求二阶导得 $\langle\ddot{c},c\rangle+\langle\dot{c},\dot{c}\rangle=0$. 由于 $s$ 为弧长参数故 $|\dot{c}|=1$, 即 $\langle\ddot{c},c\rangle=-1$. $c$ 是大圆上的位置向量; $\dot{c}$ 沿大圆切线, 也落在平面里; 对 $\langle{}c(s),a\rangle=0$ 求二阶导得 $\langle\ddot{c}(s),a\rangle=0$, 即 $\ddot{c}$ 也落在平面里; 对 $|\dot{c}|=1$ 求导得知 $\langle\ddot{c},\dot{c}\rangle=0$, 则 $\ddot{c}$ 只有 $c$ 方向的分量, 即 $\ddot{c}=\langle\ddot{c},c\rangle{}c=-c$.

- 证明单位球面的测地线只能是大圆.

测地线的条件为 $\nabla_{\dot{c}}\dot{c}=0$, 这意味着 $\ddot{c}$ 只剩下了法向分量, 即 $\ddot{c}\propto{}n=c$. 则存在 $\lambda$ 使得 $\ddot{c}=\lambda{}c$. 两侧对 $c$ 求内积得 $\langle\ddot{c},c\rangle=\lambda$, 而已知 $\langle\ddot{c},c\rangle=-1$, 则 $\ddot{c}=-c$, 这正是大圆.

- Poincaré 圆盘的第一基本形式 $I=\frac{du^2+dv^2}{(1-(u^2+v^2))^2}$ 上, 在正交网下求解&nbsp;$u=\mathrm{const}$ 是测地线的条件.

已知曲线 $u^1=\mathrm{const}$ 是测地线的充要条件是 $\partial_{1}g_{22}\equiv0$. 代入本题中为 $-2(1-u^2-v^2)^{-3}(-2u)\equiv0$, $u$ 为常数则 $u=0$.

- 推导 $I=\frac{du^2+dv^2}{(1-(u^2+v^2))^2}$ 在极坐标 $(\rho,\theta)$ 下的方程

极坐标换元: $\begin{cases}u=\rho\cos\theta,\\v=\rho\sin\theta.\end{cases}$, 则 $du=\cos\theta{}d\rho-\rho\sin\theta{}d\theta$, $dv=\sin\theta{}d\rho+\rho\cos\theta{}d\theta$. 代入得 $D=\frac{d\rho^2+\rho^2d\theta^2}{(1-\rho^2)^2}$.

- 证明 Poincaré 圆盘的直径 $\theta=\mathrm{const}$ 是测地线.

已知曲线 $u^2=\mathrm{const}$ 是测地线的充要条件是 $\partial_{2}g_{11}\equiv0$ 代入本题中为 $\partial_{\theta}\frac{1}{(1-\rho^2)^2}\equiv0$, 故直径是测地线.

- 回忆两个圆在交点处正交的定义与条件.

两个圆在交点处相交, 意味着连接交点与圆心, 该连线既是各自的半径也是对方的切线. 代数条件为两圆心距离的平方为各自半径平方和.

- 证明 Poincaré 圆盘与 $\partial{}D$ (单位圆) 正交的圆也是测地线.

已知单位圆为 $u^2+v^2=1$, 与其正交的圆写作 $r(\rho,\phi)=(a+\rho\cos\phi,\rho\sin\phi)$, 其中 $a$ 为常数, 且正交条件满足 $a^2=R^2+1$. 则此时相当于令 $\rho\equiv{}R$. 因此 $r_\rho=(\cos\phi,\sin\phi)$, $r_\phi=(-\rho\sin\phi,\rho\cos\phi)$, 则其在欧式度量下的 $g_{\alpha\beta}$ 为 $g_{11}=1$, $g_{12}=g_{21}=0$, $g_{22}=\rho^2$. 而由于 Poincaré 圆盘的第一基本形式为 $I=\frac{du^2+dv^2}{(1-(u^2+v^2))^2}$, 说明其使用的是新度量, 相较于欧式的 $I=du^2+dv^2$, 其均乘了一个 $\frac1{(1-(u^2+v^2))^2}$. 因此在新极坐标系下, $\frac1{(1-(u^2+v^2))^2}=\frac1{(1-((a+\rho\cos\phi)^2+(\rho\sin\phi)^2))^2}$ 则其在新度量下的 $g_{\alpha\beta}$ 为 $g_{11}=\frac1{(1-((a+\rho\cos\phi)^2+(\rho\sin\phi)^2))^2}$, $g_{12}=g_{21}=0$, $g_{22}=\frac{\rho^2}{(1-((a+\rho\cos\phi)^2+(\rho\sin\phi)^2))^2}$. 已知曲线 $u^1=\mathrm{const}$ 是测地线的充要条件是 $\partial_{1}g_{22}\equiv0$. 代入本题中, 依据 $a^2=R^2+1$ 化简得 $\partial_{\rho}\frac{\rho^2}{(1-((a+\rho\cos\phi)^2+(\rho\sin\phi)^2))^2}\vert_{\rho=R}=0$.

- 为什么反过来不成立?

然而, 测地线只是局部不绕路, 拉长之后可能绕大圈, 比如球面上的大圆弧, 优弧比劣弧要长.

- 什么叫割点?

割点是从一点 $P$ 出发沿着某条测地线往前走, 第一个开始不再是最短路径的点.

- 推导测地平行坐标系的第一基本形式.

由于 $s$ 为弧长参数, 则 $|r_{s}|=|\frac{dr}{ds}|=1$, 进而 $g_{11}=\langle{}r_{s},r_{s}\rangle=1$. 首先证明 $\partial_{s}g_{12}(s,t)\equiv0$. $$ \partial_{s}g_{12}(s,t)=\partial_{s}\langle{}r_s,r_t\rangle=\langle{}r_{ss},r_{t}\rangle+\langle{}r_{s},r_{st}\rangle. $$ 对于 $\langle{}r_{ss},r_{t}\rangle$, 由于 $s$-曲线为测地线, 则 $r_{ss}\parallel{}n\perp{}r_{t}$, 则 $\langle{}r_{ss},r_{t}\rangle=0$; 对于 $\langle{}r_{s},r_{st}\rangle$, 已知 $g_{11}\equiv1$, 则 $\partial_{t}g_{11}=2\langle{}r_{s},r_{ts}\rangle=0$, 即 $\langle{}r_{s},r_{st}\rangle=0$. 于是 $\partial_{s}g_{12}(s,t)\equiv0$, 则 $g_{12}(s,t)=g_{12}(0,t)$, 这回到了最初的 $\Gamma$ 上. 由于构造时要求 $r_s\perp{}r_t$, 则 $g_{12}(s,t)\equiv0$. 因此第一基本形式为 $I=ds^2+g_{22}dt^2$.

- 直观说明测地线的唯一性.

曲面 $M$, $P\in{}M$, $T_PM$ 为 $P$ 点的切空间. 则对任意向量 $w\in{}T_PM$, 存在唯一的测地线 $\gamma_w(s)$ 满足初值条件: $\gamma_w(0)=P$, $\gamma_w'(0)=w$.

- 什么是指数映射? 证明 $d\exp_P|_0=\mathrm{Id}$.

$\exp_P(w):=\gamma_w(1)$. 考虑 $\exp_P(\epsilon{}w)=\gamma_w(\epsilon)$, 两侧对 $\epsilon$ 求导并令 $\epsilon\to0$: $d\exp_P|_0=\mathrm{Id}=\gamma_w'(0)=w$, 即 $d\exp_P|_0=\mathrm{Id}$.

- 什么是法坐标系?

曲面 $M$, $P\in{}M$, 考虑指数映射 $\exp_P(w):T_PM\to{}M$. 由于切空间是线性空间, 则存在一组基 $\{e_\alpha\}$ 使得 $w=x^\alpha{}e_\alpha$. 则在点 $\exp_P(w)$ 处, 定义局部坐标 $x=(x^1,\dots,x^n)$. $\{x^\alpha\}$ 即为以 $P$ 为原点的法坐标系.

- 证明法坐标系下的性质 $\Gamma^\alpha{}_{\beta\gamma}(P)=0$,&nbsp; $\partial_\gamma{}g_{\alpha\beta}(P)=0$.

设测地线 $x^\alpha$ 在 $P$ 为原点的法坐标系下的坐标为 $x^\alpha(t)=v^\alpha{}t$. 则 $(x^\alpha)'=v^\alpha$, $(x^\alpha)''=0$. 代入测地线方程 $(x^\alpha)''+\Gamma^{\alpha}{}_{\beta\gamma}(x)(x^\beta)'(x^\gamma)'=0$ 中得 $\Gamma^{\alpha}{}_{\beta\gamma}(tv)v^{\beta}v^{\gamma}=0$, 令 $t\to0$ 得 $\Gamma^{\alpha}{}_{\beta\gamma}(P)=0$. 依据 Christoffel 的转化式, $\Gamma_{\alpha\beta\gamma}=g_{\alpha\epsilon}\Gamma_{\epsilon}{}_{\beta\gamma}$, 即 $\Gamma_{\alpha\beta\gamma}=0$. 依据第一类 Christoffel 公式, $\partial_{\alpha}g_{\beta\gamma}+\partial_{\beta}g_{\alpha\gamma}-\partial_{\gamma}g_{\alpha\beta}=0$. 轮换指标可得 $\partial_{\alpha}g_{\beta\gamma}+\partial_{\gamma}g_{\alpha\beta}-\partial_{\beta}g_{\alpha\gamma}=0$, $\partial_{\gamma}g_{\alpha\beta}+\partial_{\beta}g_{\alpha\gamma}-\partial_{\alpha}g_{\gamma\beta}=0$. 联立解得 $\partial_{\gamma}g_{\alpha\beta}=0$.

- 默写并证明测地极坐标下度量的三条性质.

$I=ds^2+g_{22}dt^2$. 固定 $t$, 遍历 $s$, 则 $r(s,t)$ 为测地线, 以 $s$ 为弧长参数. 则 $|r_s|\equiv1$, 进而 $g_{11}=1$. 已知 $s$ 与 $t$ 时刻正交, 则 $g_{12}=\langle{}r_s,r_t\rangle=0$ 综上, $I=ds^2+g_{22}dt^2$; $\lim_{s\to0}\sqrt{g_{22}}=0$. 由于 $d\exp_P|_0=\mathrm{Id}$, 则 $s\to0$ 时, $r(s,t)=\exp_P(se(t))\to{}se(t)\to0$, 则 $|r_t|\to0$; $\lim_{s\to0}(\sqrt{g_{22}})_s=1$. 已知 $s\to0$ 时, $r(s,t)=\exp_P(se(t))\to{}se(t)$, 则 $r_t(s,t)=se'(t)$, $\partial_s|r_t||_{s=0}=1$.

- $K$ 与 $g_{22}$ 的关系是什么?

依据正交网下的 Gauss 曲率公式, 将 $g_{11}=1$, $g_{12}=0$ 代入得 $K=-\frac{(\sqrt{g_{22}})_{ss}}{\sqrt{g_{22}}}$.

- 如何计算 $g_{22}$?

令 $G=\sqrt{g_{22}}$. 由 $K=-\frac{(\sqrt{g_{22}})_{ss}}{\sqrt{g_{22}}}$ 知 $G_{ss}+KG=0$. 再配上初值 $G(0,t)=0$, $G_{s}(0,t)=1$, 则解存在唯一. 最后 $g_{22}=G^2$.

- 回忆如何解常微分方程 $\ddot{x}+kx=0$?

换元降阶. 令 $y_1=x$, $y_2=\dot{x}$, 则方程化为 $\begin{bmatrix}\dot{y}_1\\\dot{y}_2\end{bmatrix}=\begin{bmatrix}0&1\\-k&0\end{bmatrix}\begin{bmatrix}y_1\\y_2\end{bmatrix}$. 特征方程 $|\lambda{}I-A|=\lambda^2+k=0$, 则解得 $\lambda=\pm\sqrt{-k}$. 当 $k\ne0$ 时, 两个 $\lambda$ 不相等. 故通解为 $x=C_{1}e^{\sqrt{-k}s}+C_{2}e^{-\sqrt{-k}s}$. 回忆: $\dot{y}=Jy$ 的通解为 $y=e^{Js}C$. 当 $k=0$ 时, $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}$. 其代数重数为 $2$, 几何重数为 $1$. 因此 Jordan 块 $J=\begin{bmatrix}0&1\\0&0\end{bmatrix}$, 进而 $e^{Js}=\begin{bmatrix}1&s\\0&1\end{bmatrix}$. 通解为 $x=C_{1}e^{0s}+C_{2}se^{0s}=C_1+C_2s$. 回忆: $e^{J}$ 的求解用到了 Taylor 展开 $e^{Js}=\sum_{n=0}^{\infty}\frac{(Js)^n}{n!}$.

- 常曲率曲面的度量有哪三种?

已知 $K$ 为常数. 则 $K=0$ 时. $G_{ss}=0$. 通解为 $G=C_{1}s+C_{2}$. 代入初值解得 $G=s$, 则度量为 $I=ds^2+s^2dt^2$.; $K=\frac{1}{a^2}$ 时. $G_{ss}+\frac{1}{a^2}G=0$, 通解为 $G=C_{1}\sin\frac{s}{a}+C_{2}\cos\frac{s}{a}$. 代入初值解得 $G=a\sin\frac{s}{a}$, 则度量为 $I=ds^2+a^2\sin^2\frac{s}{a}dt^2$; $K=-\frac{1}{a^2}$ 时. $G_{ss}-\frac{1}{a^2}G=0$, 通解为 $G=C_{1}\sinh\frac{s}{a}+C_{2}\cosh\frac{s}{a}$. 代入初值解得 $G=a\sinh\frac{s}{a}$, 则度量为 $I=ds^2+a^2\sinh^2\frac{s}{a}dt^2$;

- 光滑曲面 (整体) 的定义有哪两个条件, 为什么"曲面片"不够用?

$\Sigma=\bigcup_\alpha\Sigma_\alpha$, 要求: 每片 $\Sigma_\alpha$ 是正则曲面片; 任意 $\Sigma_\alpha\cap\Sigma_\beta$ 仍是曲面片. 曲面片是单参数区域之像, 描述不了球面, 圆柱面这类闭合对象: 单张参数化必有一处退化或漏点 (如球面的极点), 故必须多片拼接.

- 可定向曲面的定义要求什么?

存在坐标系 $\{\Sigma_\alpha\}$ 与每片的定向 $n_\alpha$, 使 诸片覆盖 $\Sigma$; $\Sigma_\alpha\cap\Sigma_\beta\ne\emptyset$ 时 $n_\alpha=n_\beta$. 于是 $n(P)=n_\alpha(P)$ 是整体光滑的单位法向量场.

- 什么是紧致曲面? 什么是 (流形) 边界点?

依据 Heine-Borel 定理, $\mathbb{R}^n$ 的子集紧 $\Leftrightarrow$ 有界闭. 因此曲面 $S\subset\mathbb{R}^{3}$ 紧当且仅当其闭. 二维流形 $M$ 的边界点定义为: 局部同胚于上半平面 $\{(u,v):v\ge0\}$, 且映到 $v=0$.

- 光滑曲面 $\Sigma$ 的一个三角剖分是什么? 其三条要求是什么?

... 内部点? ... 边界点? ... 顶点?

光滑曲面 $\Sigma$ 的一个三角剖分把 $\Sigma$ 写成一族的曲边三角形片的并. 其中, 每点在某个三角形上, 内部点属唯一三角形; 边上的非顶点恰属两个三角形, 且该点在两者内部的并中; 顶点处只有有限个三角形, 任两三角形至多有一条公共边.

- 什么是卡? 什么是拼接映射?

卡是用来拼接整个曲面的光滑曲面片单元. 拼接映射 $\phi$ 输入一个落在重叠区域上的圆柱点, 先用第一张卡读出坐标 $(u,v)$, 再换成第二张卡的坐标 $(\tilde{u},\tilde{v})$, 即 $\phi=r_2^{-1}\circ{}r_1$.

- 给出圆柱面分别漏 $0$ 与 $\pi$ 的两张卡. 其拼接映射是什么?

卡 $D_1=\{(u,v):0<{}{}u<{}2\pi\}$, 卡 $D_2=\{(u,v):-\pi<{}{}u<{}\pi\}$. 重叠处的拼接映射 $$ (\tilde{u},\tilde{v})=\phi(u,v)=r_2^{-1}\circ{}r_1(u,v)=\begin{cases}(u,v),&\theta\in(0,\pi)\\(u-2\pi,v).&\theta\in(\pi,2\pi)\end{cases} $$

- 给出球面分别漏南北两级的两张卡. 其拼接映射是什么?

已知球极投影 (南 $/$ 北极) $\pi:S^2\setminus\{0,0,\mp1\}\to\mathbb{R}^2$ 的参数方程为 $\pi(x,y,z)=(\frac{x}{1\pm{}z},\frac{y}{1\pm{}z})$, 其中 $x^2+y^2+z^2=1$. 重叠处的拼接映射 $(\tilde{u},\tilde{v})=\phi(u,v)=r_2^{-1}\circ{}r_1(u,v)$, 其中 $(u,v)$ 为北极坐标, $(\tilde{u},\tilde{v})$ 为南极. 则 $u=\frac{x}{1-z}$, $v=\frac{y}{1-z}$. 依据 $x^2+y^2+z^2=1$ 联立得 $\frac{1}{u^2+v^2}=\frac{1-z}{1+z}$. 而 $\tilde{u}=\frac{x}{1+z}$, $\tilde{v}=\frac{y}{1+z}$, 则 $\tilde{u}=\frac{x}{1-z}\frac{1-z}{1+z}=\frac{u}{u^2+v^2}$, 同理 $\tilde{v}=\frac{v}{u^2+v^2}$. 则拼接映射 $\phi(u,v)=(\frac{u}{u^2+v^2},\frac{v}{u^2+v^2})$.

- 为什么 Möbius 带不可定向?

由于 Möbius 带只有一个面, 故虽然沿中线绕行一周看似能回到同一点, 参数化给出的法向却是反向的. 因此不可定向.

- 给出圆柱面分别漏 $0$ 与 $\pi$ 的两张卡. 说明它们为什么拼得上.

卡 $D_1=\{(u,v):0<{}u<{}2\pi\}$, 卡 $D_2=\{(u,v):-\pi<{}u<{}\pi\}$. 重叠处的拼接映射 $(\tilde{u},\tilde{v})=\phi(u,v)$ $=r_2^{-1}\circ{}r_1(u,v)=\begin{cases}(u,v),&\theta\in(0,\pi)\\(u-2\pi,v).&\theta\in(\pi,2\pi)\end{cases}$ 由于 $\cos,\sin$ 以 $2\pi$ 为周期, 则 $n_1=n_2$, 两张卡法向完全一致, 故能拼上.

- 单位球面有边吗? 单位圆盘呢?

单位球面无边. 每个局部片都可借助球极投影在整张平面上找到局部同胚; 单位圆盘无边. 圆盘的 (拓扑) 边界点上的邻域只有一部分属于圆盘, 故不可能同胚于整个平面, 最多同胚到上半平面 $H=\{(x,y)\in\mathbb{R}^{2}:y\ge0\}$.

- 证明紧致 (无边) 曲面上必有一点使 $K>0$.`

设 $f(P)=|r(P)|^2$ 在 $P_0$ 取最大, 则 $df(P_0)=2\langle{}r(P_0),v\rangle=0$. 由于对任意的切向量 $v\in{}T_{P_0}S$, $df(v)=2\langle{}r,v\rangle=0$, 则 $r(P_0)$ 与法向量平行, 设 $\lambda\ne0$ 满足 $r(P_0)=\lambda{}n(P_0)$. 取曲面上的弧长参数曲线 $r(t)$, 定义 $r(0)=P_0$. 则 $f(t)=\langle{}r(t),r(t)\rangle$, $\frac12f'(t)=\langle\dot{r},r\rangle$, $\frac12f''(t)=\langle\ddot{r},r\rangle+1$. 由于 $f$ 在 $t=0$ 处取最大, 故局部凸: $\frac12f''(0)\le0$, 即 $\langle\ddot{r},r\rangle+1\le0$. 将 $\ddot{r}$ 代入 Gauss 公式分解, 则 $\langle\ddot{r},r\rangle+1=\lambda{}k_n+1\le0$ 而 $\lambda{}k_n\le-1$, $|\lambda||k_n|\ge1$, 即 $|k_n|\ge \frac{1}{|\lambda|}$, $K=k_{1}k_{2}\ge\frac{1}{\lambda^2}\ge0$, 是椭圆点.

- 什么是 Euler 示性数? 为什么这么定义?

设曲面一个三角剖分中, $v$ 为顶点数, $e$ 为边数, $f$ 为面数. 定义 Euler 示性数为 $\chi=f-e+v$. 如此定义是为了保证在合法剖分下, 次数保持不变. 合法剖分包括: 加顶点. 则 $e$ 与 $v$ 同时 $+1$, $\chi$ 需要不变; 加对角线. 则 $e$ 与 $f$ 同时 $+1$, $\chi$ 需要不变. 就这样定义出 $\chi=f-e+v$ 了.

- 证明 $3f=2e_{I}+e_{B}$, $e_{B}=v_{B}$. 另外, 有 $e_{I}=v_{I}$ 吗?

$3f=2e_{I}+e_{B}$. 查剖分三角形的全部边, 每个三角形有 $3$ 条边, 它们分别是被查了 $2$ 遍的内部边和查了 $1$ 遍的外部边. $e_{B}=v_{B}$. 由于三角形的边界为简单闭曲线, 则边数等于点数; 没有 $e_{I}=v_{I}$. 因为内部的三角形剖分可以任意细, 此时边数与点数没有明确关系.

- 默写并证明整体 Gauss-Bonnet 定理.

$$ \iint_DKdA+\int_{\partial{}D}k_gds+\sum_i\alpha_i=2\pi\chi(D). $$ 使用三角剖分, 逐片用局部 Gauss-Bonnet 再求和. 已知局部 Gauss-Bonnet 公式: $$ \iint_{T_i}KdA+\int_{\partial{}{T_i}}k_gds+\sum_{j=1}^{3}(\pi-\beta_{k,j})=2\pi, $$ 其中 $\beta_{k,j}$ 是 $T_k$ 的内角. 求和得 $$ \sum_{k=1}^f\iint_{T_k}KdA+\sum_{k=1}^f\int_{\partial{}{T_k}}k_gds+\sum_{k,j}(\pi-\beta_{k,j})=2\pi{}f. $$ 其中: $\sum_{k=1}^f\iint_{T_k}KdA=\int_DKdA$. 直接相加即可; $\sum_{k=1}^f\int_{\partial{}{T_k}}k_gds=\int_{\partial{}D}k_gds$. 在三角片边界上出现两次而方向相反相消; $$ \sum_{k,j}(\pi-\beta_{k,j})=\sum_{k=1}^{f}\sum_{j=1}^{3}(\pi-\beta_{k,j})=3\pi{}f-\sum\beta. $$ 而 $\sum\beta=\sum_{I}\beta+\sum_{B}\beta$, 其中 $\sum_{I}\beta=2\pi{}v_{I}$, $\sum_{B}\beta=\pi{}v_{B}-\sum_i\alpha_i$. 则 $\sum\beta=2\pi{}v_{I}+\pi{}v_{B}-\sum_i\alpha_i$. 代回求和 Gauss-Bonnet 式子得 $$ \iint_DKdA+\int_{\partial{}D}k_gds+\sum_i\alpha_i=\pi(2v_{I}+v_{B}-f). $$ 由于 $3f=2e_{I}+e_{B}$, $e_{B}=v_{B}$, 则 $2v_{I}+v_{B}-f=2v_{I}-2e_{I}+2f=2\chi$.

- 什么是亏格 $g$? 球的亏格是多少? 环面呢? $\chi$ 与亏格是什么关系?

亏格是曲面上洞的个数. 球的亏格 $g=0$, 环面 $g=1$. $\chi=2(1-g)$. 举例归纳即得.

- 分别求解球面, 环面, 双环面的亏格 $g$,&nbsp;Euler 示性数 $\chi$, 全 Gauss 曲率积分 $\iint{}KdA$.

已知闭 (无边) 紧致可定向曲面的 Gauss–Bonnet 为 $\iint_{\Sigma}KdA=2\pi\chi(\Sigma)$. 球面无洞故亏格 $g=0$, 进而 Euler 示性数 $\chi=2$, 曲率积分 $\iint{}KdA=4\pi$; 环面有一个洞故亏格 $g=1$, 进而 Euler 示性数 $\chi=0$, 曲率积分 $\iint{}KdA=0$; 双环面有两个洞故亏格 $g=2$, 进而 Euler 示性数 $\chi=-2$, 曲率积分 $\iint{}KdA=-4\pi$.
