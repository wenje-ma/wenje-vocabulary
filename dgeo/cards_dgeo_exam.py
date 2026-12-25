# -*- coding: utf-8 -*-
# 微分几何期末真题题卡: 2024.md 7 题 + 2025.md 6 题, 按大题成卡共 12 张.
# 2024 第 6 题 (圆柱面沿螺旋线平行向量场) 并入第 7 题前作为平行移动计算例.
# 口径: 正面=原题面(小问 "- " 分条), 背面=关键步加结果; 公式行内 $...$, 分段 <br><br>.
# 比较符留在数学环境内; 非数学处比较符写 &lt;/&gt;.

CARDS = [
# ==================== 2024 ====================
(
r"dgq::exam2024",
r"**2024 · 1**<br><br>- 已知曲线 $r(t)=(a\cos{}t,a\sin{}t,bt)$, 其中 $a&gt;0$, $b&gt;0$ 为参数. 试确定其弧长参数, 曲率, 挠率, Frenet 标架.<br><br>- 对于固定的参数 $a&gt;0$, 是否参数 $b$ 越大, 上述曲线的挠率越大?",
r"$r'=(-a\sin{}t,a\cos{}t,b)$, $|r'|=\sqrt{a^2+b^2}$, 弧长参数 $s=\int_0^t|r'|dt=\sqrt{a^2+b^2}t$.<br><br>"
r"一般参数公式 $\kappa=\frac{|r'\wedge{}r''|}{|r'|^3}$, $\tau=\frac{(r',r'',r''')}{|r'\wedge{}r''|^2}$. 算得 $|r'\wedge{}r''|=a\sqrt{a^2+b^2}$, 混合积 $(r',r'',r''')=a^2b$, 故 $\kappa=\frac{a}{a^2+b^2}$, $\tau=\frac{b}{a^2+b^2}$.<br><br>"
r"Frenet 标架: $t=\frac{r'}{|r'|}=(\frac{-a\sin{}t}{\sqrt{a^2+b^2}},\frac{a\cos{}t}{\sqrt{a^2+b^2}},\frac{b}{\sqrt{a^2+b^2}})$, $n=(-\cos{}t,-\sin{}t,0)$, $b=t\wedge{}n=(\frac{b\sin{}t}{\sqrt{a^2+b^2}},-\frac{b\cos{}t}{\sqrt{a^2+b^2}},\frac{a}{\sqrt{a^2+b^2}})$.<br><br>"
r"$\tau(b)=\frac{b}{a^2+b^2}$, 求导 $\tau'(b)=\frac{a^2-b^2}{(a^2+b^2)^2}$; $a$ 固定时 $b$ 越过 $a$ 后挠率反而减小, 故并非 $b$ 越大挠率越大."
),
(
r"dgq::exam2024",
r"**2024 · 2**<br><br>设 $r=r(s)$ ($0\le{}s\le{}L$) 是单位球面中的弧长参数正则闭曲线. 证明该曲线上必存在一点, 在该点处的挠率为 $0$.",
r"闭曲线有 $r(0)=r(L)$. 沿 Frenet 标架分解 $r(s)$, 其副法向分量 $b(s)$ 是连续周期函数, 连续有界函数必有极值.<br><br>"
r"在极值点处 $\dot{b}=-\tau{}n=0$, 而 $n\ne0$, 故此时 $\tau=0$."
),
(
r"dgq::exam2024",
r"**2024 · 3**<br><br>- 考虑曲面片 $S$ 以及其参数表示 $r(u,v)=(\cosh{}v\cos{}u,\cosh{}v\sin{}u,v)$. 计算 $S$ 的第一基本形式, 第二基本形式.<br><br>- 证明此曲面片 $S$ 的平均曲率恒为零, 即 $S$ 是极小曲面.<br><br>- 判断 $S$ 是否是可展曲面, 并说明理由.",
r"$r_u=(-\cosh{}v\sin{}u,\cosh{}v\cos{}u,0)$, $r_v=(\sinh{}v\cos{}u,\sinh{}v\sin{}u,1)$, $|r_u\wedge{}r_v|=\cosh^2v$, 单位法向 $n=(\frac{\cos{}u}{\cosh{}v},\frac{\sin{}u}{\cosh{}v},-\tanh{}v)$.<br><br>"
r"$g_{11}=\cosh^2v$, $g_{12}=0$, $g_{22}=\cosh^2v$; $b_{11}=-1$, $b_{12}=0$, $b_{22}=1$. 故 $I=\cosh^2v\,du^2+\cosh^2v\,dv^2$, $II=-du^2+dv^2$.<br><br>"
r"平均曲率 $H=\frac{g_{22}b_{11}-2g_{12}b_{12}+g_{11}b_{22}}{2(g_{11}g_{22}-g_{12}^2)}=0$, 故 $H\equiv0$, 是极小曲面.<br><br>"
r"$g_{12}=b_{12}=0$ 为曲率线网, Gauss 曲率 $K=\frac{b_{11}b_{22}}{g_{11}g_{22}}=-\frac{1}{\cosh^4v}\not\equiv0$; 可展曲面等价于 $K\equiv0$, 故 $S$ 不是可展曲面."
),
(
r"dgq::exam2024",
r"**2024 · 4**<br><br>- 证明平面, 球面以及圆柱面的 Gauss 曲率和平均曲率都为常数.<br><br>- 证明: 若曲面片 $S$ 的 Gauss 曲率和平均曲率都为常数, 则曲面片 $S$ 局部上一定是平面, 球面或圆柱面的一部分.",
r"平面与球面是全脐曲面, $k_1=k_2$ 恒定; 圆柱面两主曲率一个为 $0$ (沿母线), 一个为常数 (沿圆), 三者的 $K=k_1k_2$, $H=(k_1+k_2)/2$ 均为常数.<br><br>"
r"由特征方程 $k^2-2Hk+K=0$, $K,H$ 为常数则 $k_1,k_2$ 均为常数. 按主曲率分三类: $k_1=k_2=0$ 为平面; $k_1=0$, $k_2\ne0$ 为圆柱面; $k_1=k_2\ne0$ 为球面.<br><br>"
r"剩 $k_1\ne{}k_2$ 且均不为 $0$ 的情形: 曲率线网下 Codazzi 方程为 $\partial_2k_1=\frac{\partial_2g_{11}}{2g_{11}}(k_2-k_1)$, $\partial_1k_2=\frac{\partial_1g_{22}}{2g_{22}}(k_1-k_2)$. $k_1,k_2$ 常数故左端为 $0$, 又 $k_1\ne{}k_2$, 只能 $\partial_1g_{22}=\partial_2g_{11}=0$.<br><br>"
r"代入正交网 Gauss 曲率公式得 $K=0=k_1k_2$, 与两主曲率均不为 $0$ 矛盾, 此情形不存在."
),
(
r"dgq::exam2024",
r"**2024 · 5**<br><br>- 叙述测地线的定义.<br><br>- 证明平面上的测地线一定是直线.<br><br>- 设曲面片 $S$ 上有一条直线. 证明这条直线一定是曲面 $S$ 上的测地线.",
r"测地线是满足测地方程 $(\Gamma^{\epsilon}{}_{\alpha\beta}\dot{u}^{\alpha}\dot{u}^{\beta}+\ddot{u}^{\epsilon})\equiv0$ 的弧长参数曲线.<br><br>"
r"平面上 $g_{\alpha\beta}$ 均为常数, Christoffel 符号全为 $0$, 方程化为 $\ddot{u}\equiv0$, 积分得 $u$ 为一次函数, 即为直线.<br><br>"
r"曲面上的直线其普通加速度沿曲面法向, 切向分量为零, 故测地曲率 $k_g\equiv0$, 因而一定是曲面上的测地线."
),
(
r"dgq::exam2024",
r"**2024 · 7**<br><br>- 考虑伪球面 $S$ 的参数表示 $r(u,v)=(\cos{}v\cos{}u,\cos{}v\sin{}u,\ln(\sec{}v+\tan{}v)-\sin{}v)$, 其中 $0\le{}u&lt;2\pi$, $0\le{}v&lt;\frac{\pi}{2}$. 利用 Liouville 公式证明 $S$ 上的任何纬线 (即 $v=\mathrm{const}$) 的测地曲率等于 $1$.<br><br>- 利用 Gauss-Bonnet 公式证明 $S$ 的总面积为 $2\pi$.<br><br>- 确定 $r(u,v)=(\cos{}u,\sin{}u,v)$ 上沿着螺旋线 $c(t)=(\cos{}t,\sin{}t,t)$, $0\le{}t\le\pi$ 的所有平行向量场和平行移动.",
r"Liouville 公式 $k_g=\dot{\theta}-\frac{\partial_2g_{11}}{2g_{11}\sqrt{g_{22}}}\cos\theta+\frac{\partial_1g_{22}}{2g_{22}\sqrt{g_{11}}}\sin\theta$, 纬线 $v=\mathrm{const}$ 有 $\theta\equiv0$, 化简为 $k_g=-\frac{\partial_2g_{11}}{2g_{11}\sqrt{g_{22}}}$. 算得 $g_{11}=\cos^2v$, $g_{12}=0$, $g_{22}=\tan^2v$, 代入得 $k_g=1$.<br><br>"
r"Gauss-Bonnet: 伪球面 $K\equiv-1$, $k_g\equiv1$, 无折角故 $\sum_i\alpha_i=0$, 同胚于圆柱故 $\chi(D)=0$, 代入 $\iint_DK\,dA+\int_{\partial{}D}k_gds+\sum_i\alpha_i=2\pi\chi(D)$ 得 $-\iint_DdA+\int_{\partial{}D}ds=0$. 截断到 $v\in[0,v_0]$ 时边界周长 $\int_{\partial{}D}ds=2\pi(\cos{}v_0+1)$, 故面积 $\iint_DdA=2\pi(\cos{}v_0+1)$; $v\to\frac{\pi}{2}^{-}$ 时趋于 $2\pi$.<br><br>"
r"平行向量场: $r(u,v)=(\cos{}u,\sin{}u,v)$, $g_{11}=g_{22}=1$, $g_{12}=0$, Christoffel 记号恒为 $0$, 平行方程 $(V^{\epsilon})'=0$, 故 $V^u=C_1$, $V^v=C_2$, $V=C_1r_u+C_2r_v$. 沿 $c(t)$ 代入 $u(t)=v(t)=t$, 得 $V(c(t))=(-C_1\sin{}t,C_1\cos{}t,C_2)$; 初值 $V(c(0))$ 定出 $C_1,C_2$, 即平行移动结果."
),
# ==================== 2025 ====================
(
r"dgq::exam2025",
r"**2025 · 1**<br><br>设 $r(s)$ 是一条弧长参数正则空间曲线, 且其曲率 $\kappa(s)&gt;0$, 挠率 $\tau(s)\ne0$, 对于任意 $s$ 成立. 设 $t,n,b$ 是其 Frenet 标架. 定义 $\tilde{r}(s):=r(s)+\frac{1}{\kappa(s)}n(s)$.<br><br>- 试判断 $\tilde{r}(s)$ 是否是正则曲线并证明.<br><br>- 当 $r(s)$ 的曲率 $\kappa(s)$ 为常数时, 若 $\tilde{r}(s)$ 是弧长参数曲线, 试确定曲线 $r(s)$ (在相差刚体运动的意义下).<br><br>- 假设 $r(s)$ 是一条圆柱螺线, 即 $\kappa,\tau$ 均为非零常数. 试确定此时 $\tilde{r}(s)$ 是何种曲线, 并说明理由.",
r"求导 $\tilde{r}'=(\frac{1}{\kappa})'n+\frac{\tau}{\kappa}b$; 其两分量沿 $n,b$ 正交方向, 而 $\kappa&gt;0$, $\tau\ne0$, 故 $\tilde{r}'\ne0$, $\tilde{r}$ 是正则曲线.<br><br>"
r"$\tilde{r}$ 为弧长参数则 $|\dot{\tilde{r}}|\equiv1$, 即 $|\tau|\equiv\kappa$. 又 $\kappa&gt;0$, $\tau\ne0$, 二者均为正常数, 故 $r(s)$ 为圆柱螺线.<br><br>"
r"$r$ 为圆柱螺线时 $\kappa,\tau$ 常数. 设 $\tilde{r}$ 的弧长参数为 $\sigma$, 由 $|\frac{d\tilde{r}}{d\sigma}|=1$ 得 $\frac{ds}{d\sigma}=\frac{\kappa}{\tau}$; $\dot{\tilde{r}}(\sigma)=\tilde{t}\frac{\kappa}{\tau}=b$, 故 $\tilde{t}=b$. 再求导 $\dot{\tilde{t}}=-\tau{}n\frac{\kappa}{\tau}=-\kappa{}n$, 得 $\tilde{\kappa}=\kappa$ 常数, $\tilde{n}=-n$; $\tilde{b}=\tilde{t}\wedge\tilde{n}=t$, $\dot{\tilde{b}}=\kappa{}n\frac{\kappa}{\tau}=\frac{\kappa^2}{\tau}n$, 故 $\tilde{\tau}=\frac{\kappa^2}{\tau}$ 也为常数. $\tilde{\kappa},\tilde{\tau}$ 均常数, $\tilde{r}$ 仍是圆柱螺线."
),
(
r"dgq::exam2025",
r"**2025 · 2**<br><br>设曲面片 $S$ 的参数表示为 $r(u,v)=(u\cos{}v,u\sin{}v,u+v)$.<br><br>- 计算曲面片 $S$ 的第一基本形式 $I$ 和第二基本形式 $II$.<br><br>- 计算曲面片 $S$ 的 Gauss 曲率和平均曲率.<br><br>- 计算曲面片 $S$ 在参数 $(u,v)=(1,0)$ 对应的点 $(1,0,1)$ 处沿着切向量 $(1,1,2)$ 的法曲率.<br><br>- 判断该曲面是否为可展曲面, 并说明理由.",
r"$r_u=(\cos{}v,\sin{}v,1)$, $r_v=(-u\sin{}v,u\cos{}v,1)$, $r_{uu}=0$, $r_{uv}=(-\sin{}v,\cos{}v,0)$, $r_{vv}=(-u\cos{}v,-u\sin{}v,0)$. 记 $W=\sqrt{2u^2+1}$, 得 $g_{11}=2$, $g_{12}=1$, $g_{22}=u^2+1$; $b_{11}=0$, $b_{12}=-\frac{1}{W}$, $b_{22}=\frac{u^2}{W}$. 故 $I=2du^2+2dudv+(u^2+1)dv^2$, $II=-\frac{2}{W}dudv+\frac{u^2}{W}dv^2$.<br><br>"
r"$K=\frac{b_{11}b_{22}-b_{12}^2}{g_{11}g_{22}-g_{12}^2}=-\frac{1}{(2u^2+1)^2}$.<br><br>"
r"$H=\frac{g_{22}b_{11}-2g_{12}b_{12}+g_{11}b_{22}}{2(g_{11}g_{22}-g_{12}^2)}=\frac{u^2+1}{(2u^2+1)^{3/2}}$.<br><br>"
r"点 $(1,0)$ 处切向量 $(1,1,2)=r_u+r_v$, 故 $du=dv=1$; 代入得 $I=6$, $II=-\frac{1}{\sqrt{3}}$, 法曲率 $k_n=\frac{II}{I}=-\frac{1}{6\sqrt{3}}$.<br><br>"
r"$K=-\frac{1}{(2u^2+1)^2}\not\equiv0$, 故不是可展曲面."
),
(
r"dgq::exam2025",
r"**2025 · 3**<br><br>设曲面片 $S$ 的第一基本形式 $I$ 和第二基本形式 $II$ 为 $I=II=du^2+G^{2}(u)dv^2$.<br><br>- 写出曲面片 $S$ 的 Gauss 方程和 Codazzi 方程, 并利用其确定函数 $G(u)$.<br><br>- 若进一步假设函数 $G(u)$ 满足 $G(0)=0$, $G'(0)=1$, 试确定曲面片 $S$.",
r"$I$ 与 $II$ 一致则法曲率 $k_n\equiv1$, 故主曲率 $k_1=k_2=1$, $K=1$. 代入正交网 Gauss 公式 $K=-\frac{1}{2\sqrt{g_{11}g_{22}}}(\partial_1\frac{\partial_1g_{22}}{\sqrt{g_{11}g_{22}}}+\partial_2\frac{\partial_2g_{11}}{\sqrt{g_{11}g_{22}}})$, $g_{11}=1$, $g_{22}=G^2$, 得 Gauss 方程 $G''+G=0$.<br><br>"
r"$g_{12}=b_{12}=0$ 为曲率线网; Codazzi 方程 $\partial_2k_1=\frac{\partial_2g_{11}}{2g_{11}}(k_2-k_1)$ 与 $\partial_1k_2=\frac{\partial_1g_{22}}{2g_{22}}(k_1-k_2)$ 在 $k_1=k_2\equiv1$ 时恒成立, 不给附加约束.<br><br>"
r"初值 $G(0)=0$, $G'(0)=1$ 解得 $G(u)=\sin{}u$, 故 $I=II=du^2+\sin^2u\,dv^2$; 由曲面基本定理, 曲面片 $S$ 在刚体运动与定向意义下被唯一确定, 即单位球面的一部分."
),
(
r"dgq::exam2025",
r"**2025 · 4**<br><br>- 考虑圆柱面 $S:r(u,v)=(\cos{}u,\sin{}u,v)$, $u\in(0,2\pi)$. 已知 $S$ 上的光滑切向量场 $X(u,v)=r_u+2r_v$, 选取光滑曲线 $c:[0,1]\to{}S$: $u(t)=t$, $v(t)=t$, $t\in[0,1]$. 设 $V(t):=X(u(t),v(t))$ 为沿着 $c$ 的光滑切向量场, 试求切向量场 $V(t)$ 沿曲线 $c$ 的协变导数 $\nabla_{\dot{c}}V$, 并判断 $V$ 是否为沿着 $c$ 的平行向量场.<br><br>- 叙述局部 Gauss-Bonnet 公式 (不用证明).<br><br>- 设 $D$ 是单位球面 $S^{2}(1)$ 上由三条大圆弧围成的球面三角形, 其三个内角分别为 $\alpha=\frac{\pi}{2}$, $\beta=\frac{\pi}{3}$, $\gamma=\frac{\pi}{4}$. 试利用局部 Gauss-Bonnet 公式计算该球面三角形的面积.",
r"协变导数 $\nabla_{\dot{c}}V=((V^{\epsilon})'+V^{\alpha}\dot{u}^{\beta}\Gamma^{\epsilon}{}_{\alpha\beta})r_{\epsilon}$. 圆柱面 $g_{11}=g_{22}=1$, $g_{12}=0$, Christoffel 记号恒为 $0$, 式化为 $\nabla_{\dot{c}}V=(V^{\epsilon})'r_{\epsilon}$. $X=r_u+2r_v$ 即 $V^u=1$, $V^v=2$ 均为常数, 故 $\nabla_{\dot{c}}V=0$, $V$ 是沿 $c$ 的平行向量场.<br><br>"
r"局部 Gauss-Bonnet: $\iint_DK\,dA+\int_{\partial{}D}k_gds+\sum_i\alpha_i=2\pi$, 其中 $D$ 单连通, 边界取正向 (区域在左), $\alpha_i$ 为顶点处外角.<br><br>"
r"单位球面 $K\equiv1$, 大圆弧为测地线故 $k_g\equiv0$; 三角形外角和 $\sum_i\alpha_i=3\pi-(\frac{\pi}{2}+\frac{\pi}{3}+\frac{\pi}{4})=\frac{23}{12}\pi$. 代入公式 $\iint_DdA+\frac{23}{12}\pi=2\pi$, 得面积 $\iint_DdA=\frac{\pi}{12}$."
),
(
r"dgq::exam2025",
r"**2025 · 5**<br><br>证明: 若紧致连通的定向正则曲面 $S$ 上任意一点的 Gauss 曲率非负, 则 $S$ 的 Euler 示性数等于 $2$.",
r"整体 Gauss-Bonnet: $\iint_SK\,dA+\int_{\partial{}S}k_gds+\sum_i\alpha_i=2\pi\chi(S)$. $S$ 紧致连通定向无边, 故边界项与折角项均为 $0$, 只剩 $\iint_SK\,dA=2\pi\chi(S)$.<br><br>"
r"紧致连通定向闭曲面的 Euler 示性数只可能为 $2$ (球面), $0$ (环面) 或小于 $0$ (亏格 $g\ge2$). $K\ge0$ 则积分非负, 排除 $\chi&lt;0$.<br><br>"
r"若 $\chi=0$, 则 $\iint_SK\,dA=0$, 由 $K\ge0$ 连续得 $K\equiv0$; 但平面与柱面都不紧致, 与 $S$ 紧致矛盾. 故只能 $\chi(S)=2$."
),
(
r"dgq::exam2025",
r"**2025 · 6**<br><br>考虑环面 $T^{2}:=\{(x,y,z)\vert{}z^{2}=b^{2}-(\sqrt{x^{2}+y^{2}}-a)^{2}\}$, $a&gt;b&gt;0$ 为常数.<br><br>- 请判断 $T^{2}$ 是否为正则曲面, 并简要说明理由.<br><br>- 利用参数化 $r(u,v)=((a+b\cos{}u)\cos{}v,(a+b\cos{}u)\sin{}v,b\sin{}u)$ 计算 Gauss 曲率积分 $\iint_{T^{2}}K\,d\sigma$.",
r"写成隐式方程 $F(x,y,z)=x^2+y^2+z^2+a^2-b^2-2a\sqrt{x^2+y^2}=0$. 正则曲面当且仅当 $\nabla{}F\ne0$. 若 $\nabla{}F=0$, 第三分量给 $z=0$; 前两分量给 $\sqrt{x^2+y^2}=a$, 代回 $F$ 得 $b=0$, 与 $a&gt;b&gt;0$ 矛盾. 故 $\nabla{}F\ne0$ 处处成立, $T^2$ 是正则曲面.<br><br>"
r"由整体 Gauss-Bonnet: 环面无边界, $k_g\equiv0$, 折角项为 $0$; 亏格 $g=1$, Euler 示性数 $\chi(T^2)=2(1-g)=0$. 代入 $\iint_{T^2}K\,d\sigma=2\pi\chi(T^2)=0$."
),
]
