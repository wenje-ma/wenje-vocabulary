# -*- coding: utf-8 -*-
# 微分几何大卡: 按章节主题簇归并, 一张卡覆盖一簇相关知识点.
# 三元组 (tag, front, back). 公式一律行内 $...$, 分段 <br><br>, 列表 "- ".
# 比较符写 &lt; / &gt;, 内积 \lang{}...\rang, 记号沿用库内现状 (\langle/\rangle 保留).

CARDS = [
# ==================== 第 1 章 曲线论 ====================
(
r"dgeo::1",
r"什么是正则曲线, 正则性怎样随参数变换保持? 怎样判断一个参数是弧长参数, 弧长公式与直线最短怎么证?",
r"正则曲线: $r'(t)\ne0$ 处处成立. 例 $r_1(t)=(t,t)$ 的 $r_1'=(1,1)\ne(0,0)$ 处处正则, $r_2(t)=(t^3,t^3)$ 的 $r_2'=(3t^2,3t^2)$ 在 $t=0$ 为零, 该点不正则.<br><br>"
r"参数变换 $t=t(l)$, $t'(l)\ne0$ 时 $r'(t(l))=r'(t)t'(l)$, 因子 $t'\ne0$ 故不为零, 正则性保持.<br><br>"
r"弧长参数判别: $|r'(s)|\equiv1$ 当且仅当 $s$ 为弧长参数. 弧长公式 $s=\int|r'|dt$; 折线上确界 $L=\sup_P\sum_i|r(t_i)-r(t_{i-1})|$, 上界由 $r(t_i)-r(t_{i-1})=\int{}r'dt$ 与三角不等式不超过 $\int_a^b|r'|dt$, 下界由 $r'$ 一致连续拆分逼近, 令步长趋于零证等号.<br><br>"
r"两点之间直线最短: 取单位方向 $u=\frac{P-Q}{|P-Q|}$, 由 $|r'|\ge\lang{}r',u\rang$ 两侧积分得 $\int_0^1|r'|dt\ge|P-Q|$, 等号当且仅当 $r'$ 恒与 $u$ 同向."
),
(
r"dgeo::1",
r"Frenet 标架与曲率, 挠率各怎么定义? 为什么 $\dot{t}\perp{}t$, 为什么 $\dot{t}=\kappa{}n$? 等距变换下 $\kappa,\tau$ 怎样变?",
r"弧长参数下 $\kappa=|\dot{t}|$, $n=\dot{t}/|\dot{t}|$, $b=t\wedge{}n$, $\tau=-\lang\dot{b},n\rang$.<br><br>"
r"$|t|^2=1$ 求导得 $2\lang{}t,\dot{t}\rang=0$, 即 $\dot{t}\perp{}t$; 平面内与 $t$ 垂直的方向只有 $\pm{}n$, 故 $\dot{t}$ 必沿 $n$, 由 $|\dot{t}|=\kappa$ 得 $\dot{t}=\kappa{}n$.<br><br>"
r"等距变换形式 $F(x)=Ax+b_0$, $A^{\mathsf{T}}A=I_2$. $\det{}A=1$ 保向等距下弧长, $\kappa,\tau$ 不变; $\det{}A=-1$ 反向等距下弧长与 $\kappa$ 不变, 混合积带行列式符号, $\tilde\tau=-\tau$."
),
(
r"dgeo::1",
r"空间 Frenet 方程是什么, 怎样由 Darboux 旋转向量导出? 一般参数下 $\kappa,\tau$ 公式与曲线基本定理怎么陈述?",
r"空间 Frenet 方程: $\begin{bmatrix}\dot{t}\\\dot{n}\\\dot{b}\end{bmatrix}=\begin{bmatrix}0&\kappa&0\\-\kappa&0&\tau\\0&-\tau&0\end{bmatrix}\begin{bmatrix}t\\n\\b\end{bmatrix}$.<br><br>"
r"Darboux 向量 $v=\alpha{}t+\beta{}n+\gamma{}b$ 满足 $\dot{e}=v\wedge{}e$, $e\in\{t,n,b\}$; 分别与 $t,n,b$ 做内积得 $\alpha=\tau$, $\beta=0$, $\gamma=\kappa$, 即 $v=\tau{}t+\kappa{}b$.<br><br>"
r"一般参数公式: $\kappa=\frac{|r'\wedge{}r''|}{|r'|^3}$, $\tau=\frac{(r',r'',r''')}{|r'\wedge{}r''|^2}$.<br><br>"
r"曲线基本定理: 给定 $\kappa\in{}C^1$ (平面) 或 $\kappa>0,\tau\in{}C^1$ (空间), 存在唯一 (模保向等距) 的弧长参数曲线以它们为曲率, 挠率. 将 Frenet 方程并上 $\dot{r}$, 系数连续且在紧区间上满足 Lipschitz 条件, 由一阶方程组解的存在唯一性给出局部唯一解."
),
(
r"dgeo::1",
r"密切平面是什么, 曲线三阶展开怎样离开密切平面? 挠率怎样衡量曲线是否为平面曲线?",
r"密切平面是曲线与切触阶至少二阶的平面, 比一般相切更贴身. 取 $s_0$ 处标架 $\{t_0,n_0,b_0\}$, Taylor 三阶展开为 $r(s)-r(s_0)=(s-s_0)t_0+\frac12\kappa_0n_0(s-s_0)^2+\frac16(-\kappa_0^2{}t_0+\kappa_0\tau_0b_0+\kappa_0'n_0)(s-s_0)^3+O((s-s_0)^4)$.<br><br>"
r"前两阶都在 $\operatorname{span}\{t_0,n_0\}$ 内, 从三阶项起有 $b_0$ 分量, 故从第三项起离开密切平面.<br><br>"
r"$\tau\equiv0$ 时 $\dot{b}=-\tau{}n=0$, $b$ 为常向量, 第三项不存在, 曲线始终落在密切平面内, 即挠率衡量曲线是否为平面曲线."
),
(
r"dgeo::1",
r"圆柱螺线的弧长, 曲率与挠率是多少? 一般螺旋线为什么满足 $\tau=c\kappa$? $\kappa,\tau$ 均为常数时曲线分哪三类?",
r"圆柱螺线 $r(t)=(a\cos{}t,a\sin{}t,bt)$: $r'=(-a\sin{}t,a\cos{}t,b)$, $|r'|=\sqrt{a^2+b^2}$, 弧长 $s=\sqrt{a^2+b^2}t$, 弧长参数化为 $r(s)=(a\cos\frac{s}{\sqrt{a^2+b^2}},a\sin\frac{s}{\sqrt{a^2+b^2}},b\frac{s}{\sqrt{a^2+b^2}})$.<br><br>"
r"由一般参数公式, $r'\wedge{}r''=(ab\sin{}t,-ab\cos{}t,a^2)$, $|r'\wedge{}r''|=a\sqrt{a^2+b^2}$, $(r',r'',r''')=a^2b$, 故 $\kappa=\frac{a}{a^2+b^2}$, $\tau=\frac{b}{a^2+b^2}$.<br><br>"
r"一般螺旋线切线与一定方向成定角: 存在单位常向量 $a$ 使 $\lang{}t,a\rang=\mathrm{const}$, 求导得 $\lang\dot{t},a\rang=0$, 即 $\kappa\lang{}n,a\rang=0$; 写 $a=\cos\theta{}t+\sin\theta{}b$, $a$ 与 $\theta$ 均为常数, 再求导得 $\tau=\cot\theta\kappa$.<br><br>"
r"$\kappa,\tau$ 均为常数时: $\kappa=0$ 为直线; $\kappa>0$, $\tau=0$ 为半径 $1/\kappa$ 的圆; $\kappa>0$, $\tau\ne0$ 为圆柱螺线."
),
(
r"dgeo::1",
r"球面曲线怎样用 Frenet 标架判定? 闭球面曲线上的积分等式是什么? 切线像的曲率挠率怎么算?",
r"球面曲线判定: 将 $r$ 沿标架分解 $r=\lang{}r,t\rang{}t+\lang{}r,n\rang{}n+\lang{}r,b\rang{}b$. 法平面过定点即 $\lang{}r,t\rang=0$, 求导得 $1+\kappa\lang{}r,n\rang=0$, $\lang{}r,n\rang=-\frac1\kappa$; 再求导得 $\lang{}r,b\rang=-\frac1\tau(\frac1\kappa)'$, 故 $r=-\frac1\kappa{}n-\frac1\tau(\frac1\kappa)'b$. $|r|$ 为常数即 $(\frac1\kappa)^2+(\frac1\tau(\frac1\kappa)')^2=\mathrm{const}$.<br><br>"
r"法平面过定点的曲线落在球面上: 设定点为原点, 由 $\lang{}r,t\rang=0$ 算 $\frac{d}{ds}|r|^2=2\lang{}r,r'\rang=0$, $|r|$ 为常数.<br><br>"
r"闭球面曲线: 只有 $\lang{}r,b\rang$ 同时含 $\kappa,\tau$, 求导得 $\lang{}r,b\rang'=\lang{}t,b\rang+\lang{}r,-\tau{}n\rang=\frac\tau\kappa$, 闭曲线围道积分为零, 故 $\oint\frac\tau\kappa{}ds=0$.<br><br>"
r"切线像 $\tilde{r}=t$: 弧长参数 $\sigma$ 满足 $d\sigma=\kappa{}ds$, $\tilde{r}'=n$, $\tilde{r}''=-t+\frac\tau\kappa{}b$, $\tilde{r}'\wedge\tilde{r}''=\frac\tau\kappa{}t+b$, 算得 $\tilde\kappa=\sqrt{1+(\frac\tau\kappa)^2}$, $\tilde\tau=\frac{\frac{d}{ds}(\frac\tau\kappa)}{\kappa(1+(\frac\tau\kappa)^2)}$.<br><br>"
r"切线过定点得 $\kappa\equiv0$ 是直线; 主法线过定点得 $\kappa=1/\lambda$, $\tau\equiv0$, 是半径 $|\mu|$ 的圆."
),
(
r"dgeo::1",
r"什么是曲线族的包络与脊线? 包络满足什么方程组? 滚动圆 (摆线) 的切点条件怎样刻画?",
r"包络是与族中每条曲线都相切的曲线. 单参数曲线族 $F(x,y,\alpha)=0$ 的包络满足 $\begin{cases}F(x,y,\alpha)=0,\\F_{\alpha}(x,y,\alpha)=0,\end{cases}$ 每个 $\alpha$ 选出的点既落在曲线族里, 又是包络在该成员上的切点.<br><br>"
r"脊线是各族成员奇点 (如曲线族起点) 的轨迹, 与成员不相切, 需代回验证切触; 解集可以是包络也可以是脊线.<br><br>"
r"滚动圆: 固定坐标系 $Ox^1x^2$, 附着圆心的坐标系 $C\tilde{x}^1\tilde{x}^2$, 滚动角 $\alpha$, 圆上参数 $\theta$. 固定 $\alpha$ 改变 $\theta$ 的 $\partial_\theta{}r$ 是圆的切线, 固定 $\theta$ 改变 $\alpha$ 的 $\partial_\alpha{}r$ 是摆线方向; 两切向量共线时即切点, 条件写成 $\det(\partial_\theta{}r,\partial_\alpha{}r)=0$, 方程组为 $\begin{cases}F(x,y,\alpha)=0,\\\det(\partial_\theta{}r,\partial_\alpha{}r)=0.\end{cases}$"
),

# ==================== 第 2 章 曲面的第一, 第二基本形式 ====================
(
r"dgeo::2",
r"什么是正则参数曲面, 单位法向与定向怎样定义? 第一基本形式是什么, 换参数后怎样变? 图形式 $I$ 与面积微元怎么算?",
r"参数曲面 $r(u,v)$, 例 $r(u,v)=(u,v,u^2+v^2)$ 中 $r_1=(1,0,2u)$, $r_2=(0,1,2v)$, $r_1\wedge{}r_2=(-2u,-2v,1)\ne0$ 处处成立, 是正则参数曲面. 单位法向 $n=\frac{r_1\wedge{}r_2}{|r_1\wedge{}r_2|}$.<br><br>"
r"第一基本形式 $I=\lang{}dr,dr\rang=\lang{}r_\alpha,r_\beta\rang{}du^\alpha{}du^\beta$. 换元 $u=u(\tilde{u},\tilde{v})$ 时 $[\tilde{r}_{\tilde{u}},\tilde{r}_{\tilde{v}}]=[r_u,r_v]J$, $J=\begin{bmatrix}\partial{u}/\partial\tilde{u}&\partial{v}/\partial\tilde{u}\\\partial{u}/\partial\tilde{v}&\partial{v}/\partial\tilde{v}\end{bmatrix}$, 故 $\tilde{g}=J^\top{}gJ$, 矩阵式 $I=[d\tilde{u}\ d\tilde{v}]\tilde{g}[d\tilde{u},d\tilde{v}]^{\mathsf{T}}$.<br><br>"
r"图形式 $r(x,y)=(x,y,f(x,y))$: $r_x=(1,0,f_x)$, $r_y=(0,1,f_y)$, $g_{11}=1+f_x^2$, $g_{12}=f_xf_y$, $g_{22}=1+f_y^2$, $I=(1+f_x^2)dx^2+2f_xf_ydxdy+(1+f_y^2)dy^2$.<br><br>"
r"面积微元: 小矩形之像近似以 $r_1du^1$, $r_2du^2$ 为邻边的平行四边形, 面积 $|r_1\wedge{}r_2|du^1du^2=\sqrt{g_{11}g_{22}-g_{12}^2}du^1du^2$."
),
(
r"dgeo::2",
r"第二基本形式怎么定义, 换定向时怎样变? 图形式 $II$ 系数与 Weingarten 变换是什么?",
r"第二基本形式 $II=\lang{}r_{\alpha\beta},n\rang{}du^\alpha{}du^\beta=\lang{}dr,-dn\rang=\lang{}Wv,v\rang$; 后者来自对 $\lang{}dr,n\rang=0$ 两侧求导: $\lang{}dr,dn\rang+\lang{}d^2r,n\rang=0$ 移项.<br><br>"
r"图形式: $r_x\wedge{}r_y=(-f_x,-f_y,1)$, $|r_x\wedge{}r_y|=\sqrt{1+f_x^2+f_y^2}$, $n=\frac{(-f_x,-f_y,1)}{\sqrt{1+f_x^2+f_y^2}}$, $b_{11}=\frac{f_{xx}}{\sqrt{1+f_x^2+f_y^2}}$, $b_{12}=\frac{f_{xy}}{\sqrt{1+f_x^2+f_y^2}}$, $b_{22}=\frac{f_{yy}}{\sqrt{1+f_x^2+f_y^2}}$.<br><br>"
r"参数变换下 $\tilde{r}_1\wedge\tilde{r}_2=\det{}Jr_1\wedge{}r_2$, 故 $\tilde{n}=\operatorname{sgn}(\det{}J)n$, $\tilde{II}=\operatorname{sgn}(\det{}J)II$, 同向不变反向变号; $I$ 不含 $n$, 只出现 $J^{\mathsf{T}}gJ$, 与定向无关.<br><br>"
r"Weingarten 变换 (形状算子) $W(v)=-dn(v)$, 法曲率是其 Rayleigh 商 $k_n(v)=\frac{\lang{}Wv,v\rang}{\lang{}v,v\rang}$."
),
(
r"dgeo::2",
r"两类 Christoffel 符号怎样由第一基本形式确定, 怎样互化? 自然标架的运动方程是哪三个?",
r"第一类记号定义 $\Gamma_{\alpha\beta\gamma}=\lang{}r_{\alpha\beta},r_\gamma\rang$. 在 $\partial_\alpha{}r_\beta=\Gamma_{\alpha\beta}^{\gamma}r_\gamma+b_{\alpha\beta}n$ 两侧对 $r_\varepsilon$ 做内积得 $\Gamma_{\alpha\beta\gamma}=g_{\varepsilon\gamma}\Gamma_{\alpha\beta}^{\varepsilon}$, 即两类互化.<br><br>"
r"非内积表示: 对 $g_{\alpha\beta}$ 求导并轮换指标联立, 解得 $\Gamma^{\epsilon}_{\alpha\beta}=\frac12g^{\epsilon\gamma}(\partial_{\alpha}g_{\beta\gamma}+\partial_{\beta}g_{\alpha\gamma}-\partial_{\gamma}g_{\alpha\beta})$.<br><br>"
r"自然标架运动方程: $\begin{cases}\partial_{\beta}r=r_{\beta},\\\partial_{\alpha}r_{\beta}=\Gamma_{\alpha\beta}^{\gamma}r_{\gamma}+b_{\alpha\beta}n,\\\partial_{\beta}n=-b_{\beta}^{\gamma}r_{\gamma}.\end{cases}$ 第二个为 Gauss 公式, 第三个为 Weingarten 公式."
),
(
r"dgeo::2",
r"固定一点怎样把 $g_{\alpha\beta}$ 与 $b_{\alpha\beta}$ 同时对角化?",
r"取该点单位正交主方向 $e_\alpha$ 作基, 此时 $g_{\alpha\beta}=\lang{}e_\alpha,e_\beta\rang=\delta_{\alpha\beta}$. 主方向 $v^\beta$ 与主曲率 $k$ 满足 $b_{\alpha\beta}v^\beta=kg_{\alpha\beta}v^\beta$, 化为 $b_{\alpha\beta}v^\beta=k\delta_{\alpha\beta}v^\beta$, 解特征根方程得 $b_{\alpha\beta}=\operatorname{diag}(k_1,k_2)$, 基 $v=e$."
),

# ==================== 第 3 章 法曲率, 主曲率与曲率线 ====================
(
r"dgeo::3",
r"曲面上曲线的二阶分解怎样拆成切向与法向? 法曲率为什么只依赖切方向, 主曲率与主方向怎么来?",
r"$\dot{r}=r_\alpha\dot{u}^\alpha$, $\ddot{r}=r_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta+r_\gamma\ddot{u}^\gamma$; 代入 $r_{\alpha\beta}=\Gamma^\gamma{}_{\alpha\beta}r_\gamma+b_{\alpha\beta}n$ 得 $\ddot{r}=(\ddot{u}^\gamma+\Gamma^\gamma{}_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta)r_\gamma+b_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta{}n$, 法向系数恰是法曲率 $k_n=II/I$.<br><br>"
r"设 $u$ 为单位切向量, $k_n=b_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta$, 只是切方向 (一条直线) 的函数, 与曲线本身, 走向, 参数化无关, 相切的两条曲线自然同值.<br><br>"
r"Weingarten 变换 $W(v)=-dn(v)$ 在主方向基上正交化为 $W(e_\alpha)=\kappa_\alpha{}e_\alpha$, $\alpha=1,2$; $\kappa_\alpha$ 为主曲率, $e_\alpha$ 为主方向."
),
(
r"dgeo::3",
r"Euler 公式怎么写, 法曲率的极值范围是什么? 主方向坐标下渐近方向怎样?",
r"Euler 公式 $k_n(v)=k_1\cos^2\theta+k_2\sin^2\theta$, $\theta$ 为 $v$ 与 $e_1$ 的夹角. 右端是 $k_1,k_2$ 以非负权重 (和为 $1$) 的加权平均, 故 $k_1\le{}k_n\le{}k_2$, 分别在 $\theta=0$ 与 $\theta=\pi/2$ 取到.<br><br>"
r"渐近方向是使 $k_n(v)=0$ 的切方向, 即 $II$ 的零点方向. $K<0$ 时 $II$ 不定, 在 $\mathrm{diag}(k_1,k_2)$ 基下 $k_n(a)=k_1(a^1)^2+k_2(a^2)^2=0$, $k_1,k_2$ 一正一负, 恰有两个方向."
),
(
r"dgeo::3",
r"正交参数网为什么局部存在? 什么是曲率线与脐点, 非脐点邻域主曲率怎样? 曲率线网参数下 $I,II$ 长什么样?",
r"正交参数网: 在曲面上先画一族光滑曲线, 每点切平面内有唯一与第一族切向量垂直的方向, 连成第二族, 两族交叉即正交网.<br><br>"
r"曲率线是每点切向都取主方向的曲线; 脐点是 $k_1=k_2$ 的点, Euler 公式给 $k_n=k(\cos^2\theta+\sin^2\theta)=k$, 法曲率与方向无关.<br><br>"
r"主曲率满足 $k^2-\operatorname{tr}(g^{-1}b)k+\det(g^{-1}b)=0$; 判别式 $\Delta=[\operatorname{tr}(g^{-1}b)]^2-4\det(g^{-1}b)$, 脐点等价于 $\Delta=0$, 非脐点处 $\Delta>0$ 故 $k_1,k_2$ 光滑.<br><br>"
r"正交网仅限制 $g_{12}=0$, 曲率线网还要求 $b_{12}=0$; 曲率线网下 $g_{12}=0$, $b_{\alpha\beta}=\operatorname{diag}(k_1,k_2)$, $I=g_{11}(du^1)^2+g_{22}(du^2)^2$, $II=b_{11}(du^1)^2+b_{22}(du^2)^2$."
),
(
r"dgeo::3",
r"平均曲率 $H$ 与总曲率 $K$ 怎样定义? $K,H$ 均为常数时主曲率怎样, 局部是哪几种曲面? 图形式 $K,H$ 怎么算? 四种点型怎么判?",
r"$H=\frac{k_1+k_2}{2}=\frac12\operatorname{tr}(g^{-1}b)$, $K=k_1k_2=\det(g^{-1}b)$, 特征方程 $k^2-2Hk+K=0$.<br><br>"
r"$K,H$ 都为常数时 $k_{1,2}=H\pm\sqrt{H^2-K}$ 都是常数; 局部只有平面, 球面, 圆柱面的一部分: $k_1,k_2$ 均为 $0$ 为平面, 有一个为 $0$ 为圆柱面, 均不为 $0$ 为球面.<br><br>"
r"图形式: $K=\frac{\det(b_{ij})}{\det(g_{ij})}=\frac{f_{xx}f_{yy}-f_{xy}^2}{(1+f_x^2+f_y^2)^2}$; $H=\frac{(1+f_y^2)f_{xx}-2f_xf_yf_{xy}+(1+f_x^2)f_{yy}}{2(1+f_x^2+f_y^2)^{3/2}}$.<br><br>"
r"点型: $K>0$ 时 $II$ 定号为椭圆点; $K<0$ 时 $II$ 不定为双曲点; $K=0$ 时 $II$ 退化为抛物点; $b\equiv0$ 的特殊情形叫平点."
),

# ==================== 第 4 章 曲面的基本方程与绝妙定理 ====================
(
r"dgeo::4",
r"结构方程的可积性条件是什么, 哪些是实质条件? Gauss 方程与 Codazzi 方程怎样导出, 曲率线网下怎样化简?",
r"可积性条件: 光滑向量值函数求导顺序可交换, 即 $\begin{cases}\partial_\beta\partial_\alpha{}r=\partial_\alpha\partial_\beta{}r,\\\partial_\gamma\partial_\beta{}r_\alpha=\partial_\beta\partial_\gamma{}r_\alpha,\\\partial_\gamma\partial_\beta{}n=\partial_\beta\partial_\gamma{}n.\end{cases}$ 第一组恒成立, 第二组给出 Gauss-Codazzi 方程, 第三组冗余.<br><br>"
r"Gauss 方程: 沿自然标架拆解比较切向系数, $\partial_\gamma\Gamma^\delta{}_{\alpha\beta}+\Gamma^\varepsilon{}_{\alpha\beta}\Gamma^\delta{}_{\varepsilon\gamma}-b_{\alpha\beta}b^\delta{}_\gamma=\partial_\beta\Gamma^\delta{}_{\alpha\gamma}+\Gamma^\varepsilon{}_{\alpha\gamma}\Gamma^\delta{}_{\varepsilon\beta}-b_{\alpha\gamma}b^\delta{}_\beta$.<br><br>"
r"Codazzi 方程: 比较法向系数, $\partial_\gamma{}b_{\alpha\beta}+\Gamma^\varepsilon{}_{\alpha\beta}b_{\varepsilon\gamma}=\partial_\beta{}b_{\alpha\gamma}+\Gamma^\varepsilon{}_{\alpha\gamma}b_{\varepsilon\beta}$.<br><br>"
r"曲率线网下 $g_{12}=b_{12}=0$, $b_{\alpha\alpha}=k_\alpha{}g_{\alpha\alpha}$, 代入化简得 $2g_{11}(\partial_{2}k_1)+(k_1-k_2)(\partial_{2}g_{11})=0$, $2g_{22}(\partial_{1}k_2)+(k_2-k_1)(\partial_{1}g_{22})=0$, 其余为恒等式."
),
(
r"dgeo::4",
r"曲面基本定理怎样陈述, 唯一性为什么要沿道路延拓?",
r"基本定理: 给定单连通区域上光滑的 $g_{\alpha\beta}$, $b_{\alpha\beta}$, 满足 Gauss-Codazzi 方程, 则存在唯一 (保向等距变换意义下) 的光滑正则曲面以它们为 $I,II$.<br><br>"
r"ODE 初值唯一性只能给出局部唯一性; 要得到整个 $D$ 上的唯一, 须用有限段道路覆盖 $D$, 逐段比较, 每段把前一段末端的标架当作新的初值."
),
(
r"dgeo::4",
r"曲率张量 $R_{\alpha\beta\gamma\delta}$ 怎么定义, 怎样用 $b$ 表出 $R_{1212}$? Gauss 绝妙定理与内蕴含义是什么?",
r"Gauss 方程把含 $b^\alpha{}_\beta$ 的项放一侧, 提出 $g$, 定义 $R_{\alpha\beta\gamma\delta}=b_{\beta\gamma}b_{\alpha\delta}-b_{\beta\delta}b_{\alpha\gamma}$, 故 $R_{\alpha\beta\gamma\delta}=g_{\alpha\varepsilon}(\partial_\delta\Gamma^\varepsilon{}_{\beta\gamma}-\partial_\gamma\Gamma^\varepsilon{}_{\beta\delta}+\Gamma^\tau{}_{\beta\gamma}\Gamma^\varepsilon{}_{\tau\delta}-\Gamma^\tau{}_{\beta\delta}\Gamma^\varepsilon{}_{\tau\gamma})$.<br><br>"
r"用 $b$ 表示: $R_{1212}=b_{12}^2-b_{11}b_{22}=-\det(b_{\alpha\beta})$.<br><br>"
r"绝妙定理: 由 Christoffel 记号, $R_{\alpha\beta\gamma\delta}$ 只依赖第一基本形式. 内蕴含义: $K=k_1k_2=\frac{\det{}b}{\det{}g}=-\frac{R_{1212}}{\det{}g}$, $K$ 只由 $I$ 决定."
),

# ==================== 第 5 章 特殊曲面 ====================
(
r"dgeo::5",
r"全脐曲面怎样定义, 为什么必为平面或球面? $k$ 为什么是常数, 怎样走到平面与球面? $I,II$ 系数全为常数的曲面是哪类?",
r"脐点 $k_1=k_2=k$, 则 $k=II/I=\lang{}Wv,v\rang/\lang{}v,v\rang=k$, 即 $b_{\alpha\beta}=kg_{\alpha\beta}$.<br><br>"
r"$k$ 为常数: 将 $b_{\alpha\beta}=kg_{\alpha\beta}$ 代入 Codazzi 方程, 用 $\partial_{\gamma}g_{\alpha\beta}=\Gamma_{\alpha\gamma}^{\epsilon}g_{\epsilon\beta}+\Gamma^{\epsilon}_{\alpha\beta}g_{\epsilon\gamma}$ 得 $(\partial_\gamma{}k)g_{\alpha\beta}=(\partial_\beta{}k)g_{\alpha\gamma}$; 取正交参数 $g_{12}=0$, 令 $(\alpha,\beta,\gamma)=(1,1,2)$ 得 $\partial_2k=0$, 同理 $\partial_1k=0$.<br><br>"
r"平面与球面: 由 Weingarten 式 $\partial_\beta{}n=-b_{\alpha\beta}g^{\alpha\gamma}r_\gamma=-kr_\beta$, 得 $\partial_\beta(n+kr)=0$, 故 $n+kr=c$ 为常向量; $k=0$ 时 $n$ 常得平面, $k\ne0$ 时 $|r-c/k|=1/|k|$ 得球面.<br><br>"
r"$I,II$ 系数全为常数: 全常数故 $\Gamma=0$, 代入 Gauss 方程得 $b_{\alpha\beta}b_{\gamma\delta}=b_{\alpha\delta}b_{\beta\gamma}$, 即 $\det{}b=0$, $K=0$. $b\equiv0$ 为平面; $\operatorname{rank}B=1$ 时标准型 $\begin{bmatrix}1&0\\0&0\end{bmatrix}$, $1$ 的主方向法曲率为常数, $0$ 的主方向法曲率为 $0$, 组合得圆柱面."
),
(
r"dgeo::5",
r"旋转面的参数方程, $g$, 单位法向与 $b_{\alpha\beta}$ 怎样算? 主方向与两个主曲率各是多少?",
r"旋转面 $r(t,\theta)=(x^2(t)\cos\theta,x^2(t)\sin\theta,x^3(t))$: 母线绕竖轴旋转, 到竖轴距离均摊到 $x^1,x^2$ 方向投影为 $\cos\theta,\sin\theta$, 高度恒等于 $x^3(t)$.<br><br>"
r"$r_t=((x^2)'\cos\theta,(x^2)'\sin\theta,(x^3)')$, $r_\theta=(-x^2\sin\theta,x^2\cos\theta,0)$, 则 $g_{11}=(x^{2'})^2+(x^{3'})^2$, $g_{12}=0$, $g_{22}=(x^2)^2$.<br><br>"
r"$n=\frac{r_t\wedge{}r_\theta}{|r_t\wedge{}r_\theta|}=\frac{(-(x^3)'\cos\theta,-(x^3)'\sin\theta,(x^2)')}{\sqrt{((x^2)')^2+((x^3)')^2}}$; $b_{11}=\frac{(x^2)'(x^3)''-(x^3)'(x^2)''}{\sqrt{((x^2)')^2+((x^3)')^2}}$, $b_{12}=b_{21}=0$, $b_{22}=\frac{x^2(x^3)'}{\sqrt{((x^2)')^2+((x^3)')^2}}$.<br><br>"
r"$g_{12}=b_{12}=0$ 同时成立, 故 $t,\theta$ 方向就是主方向; 主曲率 $k_\alpha=b_{\alpha\alpha}/g_{\alpha\alpha}$, $k_1=\frac{(x^2)'(x^3)''-(x^3)'(x^2)''}{(((x^2)')^2+((x^3)')^2)^{3/2}}$, $k_2=\frac{(x^3)'}{x^2\sqrt{((x^2)')^2+((x^3)')^2}}$."
),
(
r"dgeo::5",
r"常 Gauss 曲率旋转面的母线满足什么方程, 怎样积成可积形式? $K=0,1,-1$ 各是什么曲面, 伪球面的面积体积是多少?",
r"母线 $(t,\phi(t))$ 绕轴旋转, $r(t,\theta)=(t\cos\theta,t\sin\theta,\phi(t))$; $g_{11}=1+(\phi')^2$, $g_{12}=0$, $g_{22}=t^2$, 算得 $k_1=\frac{\phi''}{(1+(\phi')^2)^{3/2}}$, $k_2=\frac{\phi'}{t\sqrt{1+(\phi')^2}}$. $K=k_1k_2=\frac{\phi'\phi''}{t(1+(\phi')^2)^2}$, 母线方程 $\phi'\phi''=Kt(1+(\phi')^2)^2$.<br><br>"
r"可积形式: $(\frac{1}{1+(\phi')^2})'=-\frac{2\phi'\phi''}{(1+(\phi')^2)^2}=-2Kt$, 积分得 $\frac{1}{1+(\phi')^2}=-Kt^2+\mathrm{const}$.<br><br>"
r"三种常曲率: $K=0$ 时 $\phi'\phi''=0$, 母线为直线, 得旋转可展曲面 (平面, 圆柱面, 圆锥面); $K=1$ 时令常数取 $1$, 积分得 $\phi=\pm\sqrt{1-t^2}$, 母线是半径 $1$ 的半圆弧, 旋转后得球面; $K=-1$ 时令常数取 $0$, $\varphi=\ln\frac{1+\sqrt{1-t^2}}{t}-\sqrt{1-t^2}$, 母线是曳物线, 得伪球面.<br><br>"
r"伪球面: $1+\varphi'^2=\frac1{t^2}$, $t\in(0,1]$, 面积元 $d\mathrm{Area}=t\sqrt{1+\varphi'^2}dtd\theta=dtd\theta$, $\mathrm{Area}=2\pi$; 体积用柱壳 $V=2\pi\int_0^1t\varphi{}dt$, 其中 $\int_0^1t\ln\frac{1+\sqrt{1-t^2}}{t}dt=\frac12$, $\int_0^1t\sqrt{1-t^2}dt=\frac13$, 得 $V=\frac\pi3$."
),
(
r"dgeo::5",
r"直纹面怎么定义, 柱面, 锥面, 切线面怎样用 $c,l$ 区分? 可展曲面的等价刻画是什么, 为什么恰分三类? 直纹极小曲面有哪几种?",
r"直纹面由一族直线扫出, 参数方程 $r(t,u)=c(t)+ul(t)$; 固定 $t$ 跑遍 $u$ 的线叫母线, $l$ 是母线方向向量, $c$ 是母线上基点.<br><br>"
r"柱面 $l$ 是常向量, 母线方向恒定; 锥面 $c$ 是常向量, 母线恒定过该点; 切线面由脊线 $c(t)$ 的切向量 $l(t)=c'(t)$ 延长作母线, $l(t)\parallel{}c'(t)$.<br><br>"
r"可展直纹面等价于: $K=0$; 平面族的包络; 沿每条直母线切平面不变; 混合积 $(c',l,l')=0$; 局部等距于平面. 分类: 若 $l'\wedge{}l=0$, 由 $\lang{}l,l'\rang\equiv0$ 且 $l\ne0$ 得 $l'\equiv0$, 是柱面; 若 $l'\wedge{}l\ne0$, 混合积为零则 $c'=\lambda{}l+\mu{}l'$, 令 $\tilde{c}=c-\mu{}l$, $\tilde{c}'=(\lambda-\mu')l$; $\tilde{c}'\equiv0$ 得锥面, $\tilde{c}'\not\equiv0$ 且 $l\parallel\tilde{c}'$ 得切线面.<br><br>"
r"直纹极小曲面只有平面与正螺面."
),
(
r"dgeo::5",
r"极小旋转面满足什么微分方程, 母线是什么曲线? 怎样证明正螺面是极小曲面?",
r"极小旋转面: 由常曲率旋转面的 $k_1,k_2$, 平均曲率 $H=\frac{k_1+k_2}{2}=\frac{t\phi''+\phi'(1+(\phi')^2)}{t(1+(\phi')^2)^{3/2}}=0$, 方程 $t\phi''+\phi'(1+(\phi')^2)=0$.<br><br>"
r"悬链面: 令 $p=\phi'$, 方程 $t\frac{dp}{dt}+p(1+p^2)=0$, 分离变量积分得 $\frac{p}{\sqrt{1+p^2}}=\pm\frac{\mathrm{const}}{t}$, 进而 $\phi=a\operatorname{arccosh}\frac{t}{a}$, 即 $t=a\cosh\frac{\phi}{a}$, 母线是悬链线.<br><br>"
r"正螺面 $r(u,v)=(u\cos{}v,u\sin{}v,bv)$: $g_{11}=1$, $g_{12}=0$, $g_{22}=u^2+b^2$; $r_u\wedge{}r_v=(b\sin{}v,-b\cos{}v,u)$, $b_{11}=b_{22}=0$, $b_{12}=-\frac{b}{\sqrt{b^2+u^2}}$, 代入 $H$ 的表达式得 $H=0$."
),
(
r"dgeo::5",
r"曲面族的包络与特征线是什么? 单参数平面族的包络方程怎么写?",
r"曲面族的包络是与族中每条曲面都相切的曲面, 较曲线包络集体升维. 单参数曲面族 $F(x,y,z,\alpha)=0$ 的包络满足 $\begin{cases}F(x,y,z,\alpha)=0,\\F_{\alpha}(x,y,z,\alpha)=0,\end{cases}$ 解代表每个 $\alpha$ 选出的一条特征线, 既落在曲面族里, 又是包络在该曲面的切线; 包络正是随 $\alpha$ 变动的特征线扫出的曲面.<br><br>"
r"单参数平面族: 平面一般式 $\lang{}p,x\rang+q=0$, $p=(A,B,C)$; 受一个参数控制为 $\lang{}p(\alpha),x\rang+q(\alpha)=0$, 包络方程组 $\begin{cases}\lang{}p(\alpha),x\rang+q(\alpha)=0,\\\lang{}p'(\alpha),x\rang+q'(\alpha)=0.\end{cases}$"
),

# ==================== 第 6 章 测地线, 测地曲率与 Gauss-Bonnet ====================
(
r"dgeo::6",
r"曲面上曲线的曲率怎样分解为测地曲率与法曲率? 两个分量的几何分工是什么, 为什么 $\kappa^2=k_g^2+k_n^2$?",
r"二阶分解 $\ddot{c}=(\ddot{u}^\epsilon+\Gamma^\epsilon{}_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta)r_\epsilon+b_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta{}n$. 自然标架 $r_\epsilon$ 既非单位向量也不与 $\{t,n\}$ 正交, 改用标准标架 $\{t,n\wedge{}t,n\}$, 定义 $\ddot{c}=\dot{t}=k_g(n\wedge{}t)+k_nn$, 其中 $k_g$ 为测地曲率, $k_n$ 为法曲率.<br><br>"
r"两侧平方由勾股定理得 $\kappa^2=k_g^2+k_n^2$.<br><br>"
r"分工: $k_g$ 描述曲率在切平面内的分量, 只由 $I$ 决定; $k_n$ 描述垂直于切平面的分量, 由 $II/I$ 决定."
),
(
r"dgeo::6",
r"什么是测地线, 一般方程与正交网方程怎么写? 为什么测地线是内蕴对象?",
r"测地线是测地曲率 $k_g\equiv0$ 的曲线, 曲率只有法向部分, 即 $\ddot{u}^\epsilon+\Gamma^\epsilon{}_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta\equiv0$. 正交网 $g_{12}=0$ 下代入 Christoffel 第二记号得两个分量方程: $\ddot{u}^1+\frac12g^{11}\partial_{1}g_{11}(\dot{u}^1)^2+g^{11}\partial_{2}g_{11}\dot{u}^1\dot{u}^2-\frac12g^{11}\partial_{1}g_{22}(\dot{u}^2)^2\equiv0$, $\ddot{u}^2-\frac12g^{22}\partial_{2}g_{11}(\dot{u}^1)^2+g^{22}\partial_{1}g_{22}\dot{u}^1\dot{u}^2+\frac12g^{22}\partial_{2}g_{22}(\dot{u}^2)^2\equiv0$.<br><br>"
r"测地曲率只由 $I$ 决定, 其恒为 $0$ 的方程也只由 $I$ 决定, 故测地线是内蕴对象."
),
(
r"dgeo::6",
r"Liouville 公式怎样导出? 正交网下由 Gauss 方程算出的 $K$ 公式是什么?",
r"Liouville 公式: 正交网单位化标架 $e_\alpha=\frac{r_\alpha}{\sqrt{g_{\alpha\alpha}}}$, $n=e_1\wedge{}e_2$; 曲线切向 $t=\cos\theta{}e_1+\sin\theta{}e_2$, $n\wedge{}t=-\sin\theta{}e_1+\cos\theta{}e_2$. 由 $\lang{}e_1,e_2\rang=0$ 求导得 $\lang{}\dot{e}_1,e_2\rang+\lang{}e_1,\dot{e}_2\rang=0$, 故 $k_g=\lang\dot{t},n\wedge{}t\rang=\dot{\theta}+\lang\dot{e}_1,e_2\rang$. 用第一类 Christoffel 记号, $\lang{}r_{11},r_2\rang=-\frac12\partial_2g_{11}$, $\lang{}r_{12},r_2\rang=\frac12\partial_1g_{22}$; 又 $\sqrt{g_{11}}\dot{u}^1=\cos\theta$, $\sqrt{g_{22}}\dot{u}^2=\sin\theta$, 综上 $k_g=\dot{\theta}-\frac{\partial_2g_{11}}{2g_{11}\sqrt{g_{22}}}\cos\theta+\frac{\partial_1g_{22}}{2g_{22}\sqrt{g_{11}}}\sin\theta$.<br><br>"
r"恰当性恒等式: $\sqrt{g_{11}g_{22}}\partial_{\alpha}(\frac{f}{\sqrt{g_{11}g_{22}}})=\partial_{\alpha}f-\frac12f(\frac{\partial_{\alpha}g_{11}}{g_{11}}+\frac{\partial_{\alpha}g_{22}}{g_{22}})$.<br><br>"
r"正交网 Gauss 曲率: $K=-\frac1{2\sqrt{g_{11}g_{22}}}(\partial_{1}(\frac{\partial_1g_{22}}{\sqrt{g_{11}g_{22}}})+\partial_{2}(\frac{\partial_{2}g_{11}}{\sqrt{g_{11}g_{22}}})}$. 由 $K=-\frac{R_{1212}}{\det{}g}$ 与 Gauss 方程低指标形式取分量 $(1,2,1,2)$, 代入正交网 Christoffel 记号并用恰当性恒等式化简得到."
),
(
r"dgeo::6",
r"局部 Gauss-Bonnet 公式是什么, 各项含义? 球面二角形与多边形面积怎样算?",
r"局部 Gauss-Bonnet: $\iint_DKdA+\int_{\partial{}D}k_gds+\sum_i\alpha_i=2\pi$, $D$ 单连通, 边界取正向 (区域在左), 拐角外有顶点. $\iint_DKdA$ 衡量区域内在弯曲总量; $\int_{\partial{}D}k_gds$ 描述曲线在曲面内部偏离测地线的程度; $\sum_i\alpha_i$ 累计沿正向走过顶点时切方向转过的角度.<br><br>"
r"二角形: 单位球面 $K=1$, $\int_DKdA=\operatorname{Area}(D)$, 边界两条大圆故 $\int_{\partial{}D}k_gds\equiv0$, 每个顶点内角 $\theta$, $\sum_i\alpha_i=2\pi-2\theta$, 得 $\operatorname{Area}(D)=2\theta$.<br><br>"
r"球面多边形: 内角 $\beta_1,\dots,\beta_s$, 边界均为大圆故 $k_g$ 积分 $0$, $\sum_i\alpha_i=\sum_i(\pi-\beta_i)$, 得 $\operatorname{Area}(D)=\sum_{i=1}^{s}\beta_{i}-(s-2)\pi$; 超出平面内角和 $(s-2)\pi$ 的部分叫角超, 正是球面面积."
),
(
r"dgeo::6",
r"旋转面的经线为什么是测地线, 经纬线网为什么是曲率线网? 渐近方向与 Weingarten 变换什么关系? 两曲面正交交线上测地性与渐近性怎样互换? 锥面有几条闭测地线?",
r"旋转面 $r(t,\theta)=(t\cos\theta,t\sin\theta,\phi(t))$, 由旋转面系数 $g_{12}=b_{12}=0$, $g,b$ 同时对角, 经纬线网就是曲率线网. 经线是 $u^1$ 线, $\psi\equiv0$, $\dot\psi\equiv0$, Liouville 公式化为 $k_g=-\frac{\partial_\theta{}g_{tt}}{2g_{tt}\sqrt{g_{\theta\theta}}}$; $t$ 与 $\theta$ 互不影响, $\partial_\theta{}g_{tt}=0$, 故 $k_g=0$ 为测地曲线.<br><br>"
r"渐近线 $C$ 等价于每点切方向都是渐近方向, $II(v,v)=0$; 由 $k_n=\frac{\lang{}Wv,v\rang}{\lang{}v,v\rang}=-\frac{\lang\frac{dn}{ds},v\rang}{\lang{}v,v\rang}=0$ 与 Weingarten 变换等价.<br><br>"
r"两曲面 $S_1,S_2$ 正交, 交线 $C$, 单位切向 $t$, 法向 $n_1,n_2$, $\{t,n_1,n_2\}$ 右手系; 由 $\dot{t}=k_{g,1}(n_1\wedge{}t)+k_{n,1}n_1=k_{g,2}(n_2\wedge{}t)+k_{n,2}n_2$ 比较系数得 $k_{n,2}=-k_{g,1}$, $k_{g,2}=k_{n,1}$, 测地性与渐近性互换.<br><br>"
r"锥面闭测地线只有一条: 侧面展开成扇形, 过该点连接点与粘合像点的那条直线."
),

# ==================== 第 7 章 曲面的对应, 等距与保角 ====================
(
r"dgeo::7",
r"曲面间的对应 $\sigma$ 与自然标架, 自然基是什么? 切映射 $\sigma_*$ 在自然基下的矩阵是什么?",
r"对应 $\sigma$ 是曲面 $S$ 与 $\tilde{S}$ 的一一映射, $\sigma(r(u,v))=\tilde{r}(\tilde{u}(u,v),\tilde{v}(u,v))$. 自然标架是 $\{r_u,r_v,n=r_u\wedge{}r_v\}$, 自然基是 $\{r_u,r_v\}$, 为切平面 $T_pS$ 的一组基.<br><br>"
r"切映射 $\sigma_*$ 把 $p$ 点切向量 $T_pS$ 送到 $\sigma(p)$ 点切向量 $T_{\sigma(p)}\tilde{S}$. 两侧求导: $\sigma_*(r_u)=\tilde{r}_{\tilde{u}}\tilde{u}_u+\tilde{r}_{\tilde{v}}\tilde{v}_u$, $\sigma_*(r_v)=\tilde{r}_{\tilde{u}}\tilde{u}_v+\tilde{r}_{\tilde{v}}\tilde{v}_v$, 矩阵即 Jacobi 矩阵 $J=\begin{bmatrix}\tilde{u}_u&\tilde{u}_v\\\tilde{v}_u&\tilde{v}_v\end{bmatrix}$."
),
(
r"dgeo::7",
r"拉回 $\sigma^*\tilde{I}$ 怎么定义, 矩阵式与三个分量式是什么?",
r"设光滑映射 $\sigma:S\to\tilde{S}$, $\tilde{I}$ 是 $\tilde{S}$ 的第一基本形式, 拉回定义为 $\sigma^*\tilde{I}(a,b):=\tilde{I}(\sigma_*(a),\sigma_*(b))$, $a,b$ 为任意切向量. 写 $J=(J^i_\alpha)$, 则 $\sigma^*\tilde{I}(a,b)=\tilde{g}_{ij}J^{i}_{\alpha}a^\alpha{}J^{j}_{\beta}b^\beta$.<br><br>"
r"矩阵式 $\sigma^*\tilde{g}=J^\top\tilde{g}J=\begin{bmatrix}\tilde{u}_u&\tilde{v}_u\\\tilde{u}_v&\tilde{v}_v\end{bmatrix}\begin{bmatrix}\tilde{g}_{11}&\tilde{g}_{12}\\\tilde{g}_{21}&\tilde{g}_{22}\end{bmatrix}\begin{bmatrix}\tilde{u}_u&\tilde{u}_v\\\tilde{v}_u&\tilde{v}_v\end{bmatrix}$.<br><br>"
r"分量: $(\sigma^*\tilde{g})_{11}=\tilde{g}_{11}\tilde{u}_u^2+2\tilde{g}_{12}\tilde{u}_u\tilde{v}_u+\tilde{g}_{22}\tilde{v}_u^2$; $(\sigma^*\tilde{g})_{12}=(\sigma^*\tilde{g})_{21}=\tilde{g}_{11}\tilde{u}_u\tilde{u}_v+\tilde{g}_{12}(\tilde{u}_u\tilde{v}_v+\tilde{u}_v\tilde{v}_u)+\tilde{g}_{22}\tilde{u}_v\tilde{v}_u$; $(\sigma^*\tilde{g})_{22}=\tilde{g}_{11}\tilde{u}_v^2+2\tilde{g}_{12}\tilde{u}_v\tilde{v}_v+\tilde{g}_{22}\tilde{v}_v^2$."
),
(
r"dgeo::7",
r"切空间与余切空间, 切向量与余切向量是什么? 张量怎么定义与分类, 为什么 $g$ 是张量而 $\Gamma$ 不是?",
r"$T_pM$ 是流形 $M$ 上点 $p$ 的切向量张成的空间; $T_p^*M$ 是其对偶空间, 即 $T_pM$ 上全体线性泛函 $\omega:T_pM\to\mathbb{R}$. 切向量 $X\in{}T_pM$ 是作用在光滑函数上的方向导数; 余切向量 $\omega\in{}T_p^*M$ 是映射 $\omega:T_pM\to\mathbb{R}$.<br><br>"
r"张量在坐标变换时按张量法则变换: $\tilde{T}_{\alpha\beta}=T_{\epsilon\tau}\frac{\partial{}u^{\epsilon}}{\partial\tilde{u}^{\alpha}}\frac{\partial{}u^{\tau}}{\partial\tilde{u}^{\beta}}$, 不依赖坐标变化. $(k,l)$ 型中 $k$ 个切变量 (上标), $l$ 个余切向量 (下标); 自变量全是余切向量为协变, 全是切向量为逆变, 否则混合.<br><br>"
r"度量张量: 换元后 $\tilde{g}_{ij}=g_{\alpha\beta}\frac{\partial{}u^\alpha}{\partial\tilde{u}^i}\frac{\partial{}u^\beta}{\partial\tilde{u}^j}$, 且 $du^\alpha$ 是余切向量, 故 $g=g_{\alpha\beta}du^\alpha\otimes{}du^\beta$ 是 $(0,2)$ 协变张量.<br><br>"
r"$\Gamma$ 不是张量: 由链式法则换元后, $\tilde{\Gamma}^{\gamma}{}_{\alpha\beta}=\frac{\partial\tilde{u}^\gamma}{\partial{}u^\mu}(\Gamma^\mu_{\epsilon\tau}\frac{\partial{}u^\epsilon}{\partial\tilde{u}^\alpha}\frac{\partial{}u^\tau}{\partial\tilde{u}^\beta}+\frac{\partial^2u^\mu}{\partial\tilde{u}^\alpha\partial\tilde{u}^\beta})$, 多了二阶导数项 $\frac{\partial^2u^\mu}{\partial\tilde{u}^\alpha\partial\tilde{u}^\beta}$, 故不按张量法则变换."
),
(
r"dgeo::7",
r"等距怎样判别, 为什么等价于矩阵逐点相等? 保角的度量刻画是什么, 坐标曲线夹角怎样写? 等温参数存在定理与等温度量下的 $K$ 是什么?",
r"等距判别 $\sigma^*\tilde{I}=I$; 它对任意两个切向量 $a,b$ 成立, 即矩阵逐点相等.<br><br>"
r"保角: 两切向量夹角 $\cos\theta=\frac{\lang{}a,b\rang}{|a||b|}$. 若 $\sigma^*\tilde{I}(a,b)=\lambda^2I(a,b)$, 则 $\cos\tilde{\theta}=\frac{\lambda^2I(a,b)}{\sqrt{\lambda^2I(a,a)}\sqrt{\lambda^2I(b,b)}}=\cos\theta$, 夹角不变. 坐标曲线切向 $r_u,r_v$ 的夹角 $\cos\theta=\frac{g_{12}}{\sqrt{g_{11}g_{22}}}$.<br><br>"
r"等温参数存在定理: 光滑, 定向, 正则曲面片上每一点充分小邻域内, 可取局部参数 $(x,y)$ 使 $I=\lambda^2(x,y)(dx^2+dy^2)$.<br><br>"
r"等温度量下 $g_{12}=0$, $g_{11}=g_{22}=\rho^2$, 代入正交网 $K$ 公式得 $K=-\frac{\partial_{11}(\ln\rho)+\partial_{22}(\ln\rho)}{\rho^2}=-\frac{\Delta\ln\rho}{\rho^2}$."
),
(
r"dgeo::7",
r"圆锥面与平面扇形怎样等距, 扇形张角与半径是多少? 球极投影 (南北极) 与逆映射参数方程是什么, 拉回度量为什么是等温参数?",
r"圆锥面 $r=(u\cos{}v,u\sin{}v,hu)$: $g_{11}=h^2+1$, $g_{12}=0$, $g_{22}=u^2$, $I=(h^2+1)du^2+u^2dv^2$. 平面 $r=(\tilde{u}\cos\tilde{v},\tilde{u}\sin\tilde{v},0)$: $I=d\tilde{u}^2+\tilde{u}^2d\tilde{v}^2$. 取 $\tilde{u}=\sqrt{1+h^2}u$, $\tilde{v}=\frac{v}{\sqrt{1+h^2}}$, 代入得 $\sigma^*\tilde{I}=I$. 扇形半径即母线长度 $\sqrt{1+h^2}u$, 张角 $\frac{2\pi}{\sqrt{1+h^2}}$.<br><br>"
r"北极球极投影: 连北极 $N=(0,0,1)$ 与 $P=(x,y,z)$ 的直线交 $z=0$ 于 $(u,v,0)$, $t=\frac1{1-z}$, 投影 $\pi(x,y,z)=(\frac{x}{1-z},\frac{y}{1-z},0)$; 逆映射 $r(u,v)=(\frac{2u}{u^2+v^2+1},\frac{2v}{u^2+v^2+1},\frac{u^2+v^2-1}{u^2+v^2+1})$. 南极投影把 $1-z$ 换成 $1+z$, $\pi(x,y,z)=(\frac{x}{1+z},\frac{y}{1+z},0)$.<br><br>"
r"等温参数: 由逆映射算得 $g_{11}=\frac{4}{(u^2+v^2+1)^2}$, $g_{12}=0$, $g_{22}=\frac{4}{(u^2+v^2+1)^2}$, 故 $I=\frac{4}{(1+u^2+v^2)^2}(du^2+dv^2)$.<br><br>"
r"图形式参数 $r(x,y)=(x,y,f(x,y))$. 下半球球极参数中 $u^2+v^2<1$, 令 $x=\frac{2u}{u^2+v^2+1}$, $y=\frac{2v}{u^2+v^2+1}$, 由 $r=\frac{2\rho}{1+\rho^2}$ 解得 $\rho=\frac{1-\sqrt{1-r^2}}r$, 得 $(u,v)=\frac{1-\sqrt{1-(x^2+y^2)}}{x^2+y^2}(x,y)$."
),

# ==================== 第 8 章 协变微分与平行移动 ====================
(
r"dgeo::8",
r"切向量场沿曲线的普通导数怎样切向法向分解? 协变微分怎样定义, 四条公理怎样把 $\Gamma$ 唯一确定?",
r"向量场 $V(p)=V^\alpha(u^1,u^2)r_\alpha$; 沿曲线 $c(t)$ 取 $V(c(t))$, 求导 $\frac{d}{dt}V=((V^\varepsilon)'+V^\alpha(u^\beta)'\Gamma^\varepsilon{}_{\alpha\beta})r_\varepsilon+V^\alpha(u^\beta)'b_{\alpha\beta}n$.<br><br>"
r"协变微分: 输入沿曲线的切向量, 输出仍为切向量, 不出现法向分量; 删去 Gauss 公式分解带来的法向分量, 定义 $\nabla_{\dot{c}}V=\frac{D}{dt}V=((V^\varepsilon)'+V^\alpha(u^\beta)'\Gamma^\varepsilon{}_{\alpha\beta})r_\varepsilon$.<br><br>"
r"四条公理: 对第一变元 $C^\infty$ 线性; 对第二变元满足 Leibniz 法则; 与度量相容 $W\lang{}V_1,V_2\rang=\lang{}\nabla_WV_1,V_2\rang+\lang{}V_1,\nabla_WV_2\rang$; 挠率为零 $\nabla_{r_\alpha}r_\beta=\nabla_{r_\beta}r_\alpha$. 度量相容说明 $\Gamma$ 从线性方程解出, 无挠率说明 $\Gamma_{\alpha\beta}=\Gamma_{\beta\alpha}$, 二者联立 $\Gamma$ 被唯一确定."
),
(
r"dgeo::8",
r"抽象第一基本形式与曲面第一基本形式有什么区别? 平行移动怎么定义, 保持什么量不变?",
r"抽象第一基本形式 $I(a,b)=g_{\alpha\beta}a^\alpha{}b^\beta$, 表达式与曲面 $I$ 一致; 区别是曲面 $I$ 先有 $r(u,v)$ 才有 $g_{\alpha\beta}$, 抽象形式直接从 $g_{\alpha\beta}$ 出发反推其余概念, 脱离曲面束缚.<br><br>"
r"平行移动: 沿曲线 $c(t)$, 向量场 $V(t)$ 平行定义为 $\nabla_{\dot{c}}V=0$, 分量方程 $\frac{d}{dt}V^\beta+V^\varepsilon(u^\alpha)'\Gamma^\beta{}_{\alpha\varepsilon}=0$.<br><br>"
r"由度量相容, $V_1,V_2$ 沿 $c$ 平行时 $\frac{d}{dt}\lang{}V_1,V_2\rang=0$, 夹角余弦恒定; 取 $V=V_1=V_2$ 则 $|V|$ 恒定, 即平行移动保长度与保角."
),
(
r"dgeo::8",
r"平行移动一周的转角怎样定义, 它与测地曲率, 标架转动速率是什么关系? 和乐角为什么等于 Gauss 曲率的积分?",
r"正交标架 $\{e_1,e_2\}$, $V_0$ 到 $V_1$ 在同一切平面内的定向角 $\Delta\omega$ 即转角. 相容性取 $u=v=e_1$ 得 $\lang\nabla_{\dot{c}}e_1,e_1\rang=0$, 故 $\nabla_{\dot{c}}e_1=\lang\nabla_{c'}e_1,e_2\rang{}e_2=:be_2$, $b$ 是从 $e_1$ 向 $e_2$ 的转动速率; 平行向量在内蕴下不动, 其相对标架的角 $\omega$ 满足 $\omega'=-b$; 切向角 $\theta$ 的变化除标架转动 $-b$ 外还有曲线自身在曲面内的弯曲, 那一部分恰是 $k_g$, 故 $k_g-b=\theta'$.<br><br>"
r"和乐角: 边界光滑时 $\iint_{D_0}KdA+\int_0^Lk_gds=\int_0^L\theta'(s)ds=2\pi$, 右侧 $2\pi$ 是切向量真实转动量, $\int k_gds$ 是曲面内部实际转动量, 二者之差即 $\Delta\omega=2\pi-\int_0^Lk_gds=\iint_{D_0}KdA$."
),

# ==================== 第 9 章 测地线, 测地坐标与常曲率度量 ====================
(
r"dgeo::9",
r"为什么测地线等价于切向量沿自身平行? 正交网下坐标曲线是测地线的充要条件? 测地线的存在唯一性怎么陈述?",
r"测地线方程 $(u^\beta)''+\Gamma^\beta{}_{\alpha\varepsilon}(u)(u^\alpha)'(u^\varepsilon)'=0$; 取 $V=\dot{c}$, 方程给出 $\nabla_{\dot{c}}\dot{c}=0$, 即切向量沿自身平行.<br><br>"
r"正交网 $g_{12}=0$: $u^1=\mathrm{const}$ 时 $\dot{u}^1\equiv0$, $\ddot{u}^1\equiv0$, 充要条件是 $\partial_{1}g_{22}\equiv0$; 同理 $u^2=\mathrm{const}$ 是测地线的充要条件是 $\partial_{2}g_{11}\equiv0$.<br><br>"
r"存在唯一性: 曲面 $M$, $P\in{}M$, 对任意 $w\in{}T_PM$, 存在唯一测地线 $\gamma_w(s)$ 满足 $\gamma_w(0)=P$, $\gamma_w'(0)=w$."
),
(
r"dgeo::9",
r"单位球面上的测地线为什么恰为大圆? Poincaré 圆盘的测地线是哪些, 度量极坐标形式与两圆正交条件是什么?",
r"球面大圆: 大圆满足 $\lang{}c(s),a\rang=0$ 且 $|c|=1$; 对 $|c|^2=1$ 求二阶导得 $\lang\ddot{c},c\rang+\lang\dot{c},\dot{c}\rang=0$, 弧长参数 $|\dot{c}|=1$, 即 $\lang\ddot{c},c\rang=-1$. 对 $\lang{}c,a\rang=0$ 求二阶导得 $\lang\ddot{c},a\rang=0$, 又 $\lang\ddot{c},\dot{c}\rang=0$, 故 $\ddot{c}$ 只有 $c$ 方向分量, $\ddot{c}=\lang\ddot{c},c\rang{}c=-c$.<br><br>"
r"球面测地线: $\nabla_{\dot{c}}\dot{c}=0$ 意味着 $\ddot{c}$ 只剩法向分量, $\ddot{c}\propto{}n=c$, 写 $\ddot{c}=\lambda{}c$, 内积得 $\lambda=\lang\ddot{c},c\rang=-1$, 即 $\ddot{c}=-c$, 正是大圆.<br><br>"
r"Poincaré 圆盘 $I=\frac{du^2+dv^2}{(1-(u^2+v^2))^2}$: 由 $u=\mathrm{const}$ 是测地线的条件 $\partial_{1}g_{22}\equiv0$ 算得 $u=0$, 直径是测地线; $v=\mathrm{const}$ 同理得直径. 极坐标换元 $u=\rho\cos\theta$, $v=\rho\sin\theta$, 代入得 $D=\frac{d\rho^2+\rho^2d\theta^2}{(1-\rho^2)^2}$.<br><br>"
r"两圆正交: 交点处连线既是各自半径也是对方切线, 代数条件为两圆心距离平方等于各自半径平方和. 与单位圆正交的圆写作 $r(\rho,\phi)=(a+\rho\cos\phi,\rho\sin\phi)$, 正交条件 $a^2=R^2+1$, 令 $\rho\equiv{}R$, 代入测地线充要条件验证成立, 故也是测地线."
),
(
r"dgeo::9",
r"测地平行坐标系怎样构造, 其第一基本形式是什么? 指数映射与法坐标系是什么, 法原点处 $\Gamma$ 与 $g$ 有什么性质?",
r"测地平行坐标系: 任选曲面光滑曲线 $\Gamma(t)$, 在每点取切平面内垂直于 $\Gamma$ 的单位切向量, 沿此方向作测地线; 固定 $t$ 遍历 $s$ 的 $s$-曲线, 固定 $s$ 遍历 $t$ 的 $t$-曲线, 即坐标 $(s,t)$.<br><br>"
r"$s$ 为弧长参数, $|r_s|=1$, $g_{11}=1$; 证 $\partial_sg_{12}=0$: $r_{ss}\parallel{}n\perp{}r_t$ 故 $\lang{}r_{ss},r_t\rang=0$, $g_{11}\equiv1$ 给 $\lang{}r_s,r_{st}\rang=0$, 于是 $g_{12}(s,t)=g_{12}(0,t)=0$, 得 $I=ds^2+g_{22}dt^2$.<br><br>"
r"指数映射 $\exp_P(w):=\gamma_w(1)$; 由 $\exp_P(\epsilon{}w)=\gamma_w(\epsilon)$ 对 $\epsilon$ 求导令 $\epsilon\to0$, 得 $d\exp_P|_0=\mathrm{Id}$.<br><br>"
r"法坐标系: 切空间取基 $\{e_\alpha\}$, $w=x^\alpha{}e_\alpha$, 在 $\exp_P(w)$ 处定义局部坐标 $x=(x^1,\dots,x^n)$. 法原点处: 测地线 $x^\alpha(t)=v^\alpha{}t$, $(x^\alpha)''=0$, 代入测地线方程令 $t\to0$ 得 $\Gamma^\alpha{}_{\beta\gamma}(P)=0$, 由第一类记号转化得 $\Gamma_{\alpha\beta\gamma}=0$, 再联立 Christoffel 公式轮换解得 $\partial_\gamma{}g_{\alpha\beta}(P)=0$."
),
(
r"dgeo::9",
r"测地极坐标系怎样从法坐标得到, 度量三条性质是什么? $K$ 与 $g_{22}$ 什么关系, 怎样算 $g_{22}$?",
r"测地极坐标是极形式下的指数法坐标: 切空间取极坐标基 $(s,t)$, $w=se(t)$, 局部坐标 $r(s,t)=\exp_P(se(t))$.<br><br>"
r"三条性质: $I=ds^2+g_{22}dt^2$; 固定 $t$ 遍历 $s$ 的 $r(s,t)$ 是以 $s$ 为弧长参数的测地线, $|r_s|\equiv1$, $g_{11}=1$, $s$ 与 $t$ 正交故 $g_{12}=0$; $\lim_{s\to0}\sqrt{g_{22}}=0$ 且 $\lim_{s\to0}(\sqrt{g_{22}})_s=1$ ($d\exp_P|_0=\mathrm{Id}$, $s\to0$ 时 $r_t=se'(t)$).<br><br>"
r"$K$ 与 $g_{22}$: 正交网 $K$ 公式代入 $g_{11}=1$, $g_{12}=0$, 得 $K=-\frac{(\sqrt{g_{22}})_{ss}}{\sqrt{g_{22}}}$. 令 $G=\sqrt{g_{22}}$, 则 $G_{ss}+KG=0$, 配初值 $G(0,t)=0$, $G_s(0,t)=1$, 解存在唯一, $g_{22}=G^2$."
),
(
r"dgeo::9",
r"测地线为什么局部最短, 反例是什么, 割点怎样定义? 常系数线性 ODE 通解怎么解, 三种常曲率曲面的度量是什么?",
r"局部最短: 离起点足够近的小区域里, 测地线没有侧向拐弯, 不往旁边绕, 是两点间最短路径. 反例: 测地线只是局部不绕路, 拉长后可能绕大圈, 如球面上大圆弧优弧比劣弧长. 割点是从 $P$ 出发沿某条测地线往前走, 第一个不再是最短路径的点.<br><br>"
r"常系数 ODE $\ddot{x}+kx=0$: 令 $y_1=x$, $y_2=\dot{x}$, 化成 $\dot{y}=Jy$, $J=\begin{bmatrix}0&1\\-k&0\end{bmatrix}$, 特征方程 $\lambda^2+k=0$, $\lambda=\pm\sqrt{-k}$; $k\ne0$ 时通解 $x=C_1e^{\sqrt{-k}s}+C_2e^{-\sqrt{-k}s}$, $k=0$ 时 Jordan 块 $J=\begin{bmatrix}0&1\\0&0\end{bmatrix}$, 通解 $x=C_1+C_2s$.<br><br>"
r"常曲率度量: $K=0$ 时 $G_{ss}=0$, 解 $G=s$, $I=ds^2+s^2dt^2$; $K=\frac1{a^2}$ 时 $G_{ss}+\frac1{a^2}G=0$, 解 $G=a\sin\frac{s}{a}$, $I=ds^2+a^2\sin^2\frac{s}{a}dt^2$; $K=-\frac1{a^2}$ 时 $G_{ss}-\frac1{a^2}G=0$, 解 $G=a\sinh\frac{s}{a}$, $I=ds^2+a^2\sinh^2\frac{s}{a}dt^2$."
),

# ==================== 第 10 章 曲面的整体性质 ====================
(
r"dgeo::10",
r"光滑曲面整体定义有哪两个条件, 为什么曲面片不够用? 什么是卡与拼接映射? 圆柱面与球面的两张卡及拼接映射怎么写?",
r"光滑曲面 $\Sigma=\bigcup_\alpha\Sigma_\alpha$: 每片 $\Sigma_\alpha$ 是正则曲面片; 任意 $\Sigma_\alpha\cap\Sigma_\beta$ 仍是曲面片. 曲面片是单参数区域之像, 描述不了球面, 圆柱面这类闭合对象: 单张参数化必有一处退化或漏点 (如球面极点), 故必须多片拼接.<br><br>"
r"卡是拼接整个曲面的光滑曲面片单元; 拼接映射 $\phi=r_2^{-1}\circ{}r_1$, 先用第一张卡读出坐标 $(u,v)$, 再换成第二张卡坐标 $(\tilde{u},\tilde{v})$.<br><br>"
r"圆柱面: 卡 $D_1=\{(u,v):0<u<2\pi\}$, $D_2=\{(u,v):-\pi<u<\pi\}$, 重叠处 $(\tilde{u},\tilde{v})=\begin{cases}(u,v),&\theta\in(0,\pi)\\(u-2\pi,v),&\theta\in(\pi,2\pi).\end{cases}$<br><br>"
r"球面: 北极坐标 $u=\frac{x}{1-z}$, $v=\frac{y}{1-z}$, 南极坐标 $\tilde{u}=\frac{x}{1+z}$, $\tilde{v}=\frac{y}{1+z}$; 由 $\frac{1}{u^2+v^2}=\frac{1-z}{1+z}$ 得拼接映射 $\phi(u,v)=(\frac{u}{u^2+v^2},\frac{v}{u^2+v^2})$."
),
(
r"dgeo::10",
r"可定向曲面的定义要求什么, Möbius 带为什么不可定向? 什么是紧致曲面与边界点, 球面圆盘有没有边?",
r"定向: 存在坐标系 $\{\Sigma_\alpha\}$ 与每片定向 $n_\alpha$, 诸片覆盖 $\Sigma$; 重叠非空时 $n_\alpha=n_\beta$, 于是 $n(P)$ 是整体光滑的单位法向量场.<br><br>"
r"Möbius 带只有一个面, 沿中线绕行一周看似回到同一点, 参数化给出的法向却是反向, 故不可定向. 圆柱面两张卡因 $\cos,\sin$ 以 $2\pi$ 为周期, $n_1=n_2$, 法向完全一致, 拼得上.<br><br>"
r"紧致曲面: 依 Heine-Borel 定理, $\mathbb{R}^n$ 子集紧当且仅当有界闭, 故曲面 $S\subset\mathbb{R}^3$ 紧当且仅当其闭. 流形边界点局部同胚于上半平面 $\{(u,v):v\ge0\}$ 且映到 $v=0$. 单位球面无边, 每个局部片都可借助球极投影在整张平面上找到局部同胚; 单位圆盘也无边, 圆盘拓扑边界点邻域只有一部分属于圆盘, 最多同胚到上半平面 $H=\{(x,y):y\ge0\}$."
),
(
r"dgeo::10",
r"紧致无边曲面上为什么必有一点 $K&gt;0$? 三角剖分的要求是什么, Euler 示性数为什么这么定义?",
r"取 $f(P)=|r(P)|^2$ 在 $P_0$ 取最大, $df(P_0)=2\lang{}r(P_0),v\rang=0$, 对任意切向量 $v$ 有 $r(P_0)$ 与法向平行, 写 $r(P_0)=\lambda{}n(P_0)$, $\lambda\ne0$. 取弧长参数曲线 $r(t)$, $\frac12f'(t)=\lang\dot{r},r\rang$, $\frac12f''(t)=\lang\ddot{r},r\rang+1$; $f$ 在 $0$ 取最大故局部凸, $\frac12f''(0)\le0$, 即 $\lang\ddot{r},r\rang+1\le0$. 代入 Gauss 公式分解得 $\lambda{}k_n+1\le0$, $|\lambda||k_n|\ge1$, $K=k_1k_2\ge\frac1{\lambda^2}\ge0$, 是椭圆点.<br><br>"
r"三角剖分把 $\Sigma$ 写成一族曲边三角形片的并: 每点在某个三角形上, 内部点属唯一三角形; 边上非顶点恰属两个三角形; 顶点处只有有限个三角形, 任两三角形至多一条公共边.<br><br>"
r"Euler 示性数 $\chi=f-e+v$ ($v$ 顶点, $e$ 边, $f$ 面); 定义保证合法剖分下次数不变: 加顶点时 $e,v$ 同时 $+1$, 加对角线时 $e,f$ 同时 $+1$, $\chi$ 都不变."
),
(
r"dgeo::10",
r"剖分计数关系 $3f=2e_I+e_B$ 怎么来? 整体 Gauss-Bonnet 公式怎样由局部公式求和证明? 亏格与 Euler 示性数什么关系, 球面环面双环面的积分各是多少?",
r"计数关系: 每个三角形 $3$ 条边, 内部边被查两遍, 外部边查一遍, $3f=2e_I+e_B$; 边界为简单闭曲线故 $e_B=v_B$; 内部边数与点数无明确关系, $e_I=v_I$ 不成立.<br><br>"
r"整体 Gauss-Bonnet: $\iint_DKdA+\int_{\partial{}D}k_gds+\sum_i\alpha_i=2\pi\chi(D)$. 逐片用局部公式 $\iint_{T_i}KdA+\int_{\partial{}{T_i}}k_gds+\sum_{j=1}^{3}(\pi-\beta_{k,j})=2\pi$ 求和; 片内边界上 $k_g$ 积分出现两次方向相消, $\sum\beta=2\pi{}v_I+\pi{}v_B-\sum_i\alpha_i$, 代回得 $\iint_DKdA+\int_{\partial{}D}k_gds+\sum_i\alpha_i=\pi(2v_I+v_B-f)$; 由 $3f=2e_I+e_B$, $e_B=v_B$, 得 $2v_I+v_B-f=2\chi$.<br><br>"
r"亏格 $g$ 是曲面上洞的个数, 球 $g=0$, 环面 $g=1$, $\chi=2(1-g)$. 闭无边紧致可定向曲面 $\iint_\Sigma{}KdA=2\pi\chi$: 球面 $\chi=2$, 积分 $4\pi$; 环面 $\chi=0$, 积分 $0$; 双环面 $\chi=-2$, 积分 $-4\pi$."
),
]
