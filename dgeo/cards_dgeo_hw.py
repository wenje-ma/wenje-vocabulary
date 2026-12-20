# -*- coding: utf-8 -*-
# 微分几何作业题卡: 一题一卡 (方案 A). tag dgeo::hw::章; 正面=题面钩子, 背面=结论+关键一步.
# 公式行内 $...$, 分段 <br><br>, 列表 "- ". 比较符在数学环境内; 非数学处比较符写 &lt;/&gt;.

CARDS = [
# ==================== week1 曲线论 ====================
(
r"dgeo::hw::1",
r"向量值函数 $\boldsymbol{a}(t)$: $|\boldsymbol{a}|$ 为常数的充要条件? 方向不变的充要条件?",
r"模长恒定: $\lang\boldsymbol{a}(t),\boldsymbol{a}'(t)\rang=0$ 处处成立. 令 $f=|\boldsymbol{a}|^2$, $f'=2\lang\boldsymbol{a},\boldsymbol{a}'\rang$, 故 $f$ 常数等价于内积恒零.<br><br>"
r"方向不变: $\boldsymbol{a}(t)\wedge\boldsymbol{a}'(t)=\boldsymbol0$. 单位化 $\boldsymbol{u}=\boldsymbol{a}/|\boldsymbol{a}|$, 方向不变等价 $\boldsymbol{u}'=0$, 化为 $\boldsymbol{a}'|\boldsymbol{a}|=|\boldsymbol{a}|'\boldsymbol{a}$; 而 $|\boldsymbol{a}|'=\lang\boldsymbol{a},\boldsymbol{a}'\rang/|\boldsymbol{a}|$, 消去后得 $\boldsymbol{a}'|\boldsymbol{a}|^2=\lang\boldsymbol{a},\boldsymbol{a}'\rang\boldsymbol{a}$, 即两向量共线, 叉积为零."
),
(
r"dgeo::hw::1",
r"光滑曲线弧长积分公式与直线最短性怎么证?",
r"弧长 $s=\int_{t_1}^{t_2}|\boldsymbol{r}'(t)|dt$; 折线折线上确界 $L=\sup_P\sum_i|\boldsymbol{r}(t_i)-\boldsymbol{r}(t_{i-1})|$, 上界由 $\boldsymbol{r}(t_i)-\boldsymbol{r}(t_{i-1})=\int{}\boldsymbol{r}'dt$ 与三角不等式不超过 $\int|\boldsymbol{r}'|dt$, 下界由 $\boldsymbol{r}'$ 一致连续拆分逼近, 步长趋于零得等号.<br><br>"
r"直线最短: 取单位方向 $u=(P-Q)/|P-Q|$, 由 $|\boldsymbol{r}'|\ge\lang\boldsymbol{r}',u\rang$ 两侧积分得 $\int_0^1|\boldsymbol{r}'|dt\ge|P-Q|$, 等号当且仅当 $\boldsymbol{r}'$ 恒与 $u$ 同向."
),
(
r"dgeo::hw::1",
r"求两条曲线的曲率挠率: (1) $r=(a\cosh{}t,a\sinh{}t,bt)$; (3) $r=(a(1-\sin{}t),a(1-\cos{}t),bt)$.",
r"用一般参数公式 $\kappa=w/v^3$, $\tau=(\boldsymbol{r}',\boldsymbol{r}'',\boldsymbol{r}''')/w^2$, $v=|\boldsymbol{r}'|$, $w=|\boldsymbol{r}'\wedge\boldsymbol{r}''|$.<br><br>"
r"(1) $v^2=a^2\cosh2t+b^2$, $w^2=a^2(a^2+b^2\cosh2t)$, 混合积 $=a^2b$, 故 $\kappa=\frac{a\sqrt{a^2+b^2\cosh2t}}{(a^2\cosh2t+b^2)^{3/2}}$, $\tau=\frac{b}{a^2+b^2\cosh2t}$.<br><br>"
r"(3) $v^2=a^2+b^2$, $w^2=a^2(a^2+b^2)$, 混合积 $=-a^2b$, 故 $\kappa=\frac{a}{a^2+b^2}$, $\tau=-\frac{b}{a^2+b^2}$."
),
(
r"dgeo::hw::1",
r"球面曲线: (1) 曲率下界 $\kappa\ge1/R$ 怎么证? (2) 满足 $(\frac1\kappa)^2+(\frac1\tau(\frac1\kappa)')^2$ 为常数的曲线是什么?",
r"(1) 平移球心为原点, $|\boldsymbol{r}|^2=R^2$, 求导得 $\lang\boldsymbol{r},\boldsymbol{t}\rang=0$; 再求导用 $\dot{\boldsymbol{t}}=\kappa\boldsymbol{n}$ 得 $0=1+\kappa\lang\boldsymbol{r},\boldsymbol{n}\rang$, 故 $\lang\boldsymbol{r},\boldsymbol{n}\rang=-1/\kappa$. 由 Cauchy–Schwarz, $1/\kappa=|\lang\boldsymbol{r},\boldsymbol{n}\rang|\le|\boldsymbol{r}||\boldsymbol{n}|=R$, 即 $\kappa\ge1/R$.<br><br>"
r"(2) 记 $C=(\frac1\kappa)^2+(\frac1\tau(\frac1\kappa)')^2$ 常数. 若 $(1/\kappa)'\equiv0$ 则 $\kappa$ 常数; 否则构造辅助向量 $\tilde{\boldsymbol{r}}=\boldsymbol{r}+\frac1\kappa\boldsymbol{n}+\frac1\tau(\frac1\kappa)'\boldsymbol{b}$, 其导数只剩 $\boldsymbol{b}$ 方向分量, 由 $C$ 常数求导消为零, 故 $\tilde{\boldsymbol{r}}$ 为常向量且 $|\boldsymbol{r}-\tilde{\boldsymbol{r}}|^2=C$, 曲线落在以 $\tilde{\boldsymbol{r}}$ 为心半径 $\sqrt{C}$ 的球面上."
),
(
r"dgeo::hw::1",
r"曲线到定点最近点: 为什么 $r(t_0)-P_0$ 与 $r'(t_0)$ 垂直?",
r"令 $f(t)=|\boldsymbol{r}(t)-P_0|^2=\lang\boldsymbol{r}-P_0,\boldsymbol{r}-P_0\rang$, $f'=2\lang\boldsymbol{r}-P_0,\boldsymbol{r}'\rang$. 最近点 $t_0$ 是内点极小值, $f'(t_0)=0$, 故 $\lang\boldsymbol{r}(t_0)-P_0,\boldsymbol{r}'(t_0)\rang=0$, 即连线与切向量垂直."
),
(
r"dgeo::hw::1",
r"(1) 所有切线过定点的曲线是什么? (2) 所有主法线过定点的曲线是什么?",
r"(1) 平移定点为原点, 切线方程 $X=\boldsymbol{r}-\lambda\boldsymbol{t}$; 过原点即 $\boldsymbol{r}=\lambda\boldsymbol{t}$. 求导用 Frenet 方程 $\boldsymbol{t}=\dot{\boldsymbol{r}}=\lambda'\boldsymbol{t}+\lambda\kappa\boldsymbol{n}$, 比较系数得 $\lambda'=1$, $\lambda\kappa=0$, 故 $\kappa\equiv0$, 是直线.<br><br>"
r"(2) 主法线过原点即 $\boldsymbol{r}=\lambda\boldsymbol{n}$. 求导 $\boldsymbol{t}=\lambda'\boldsymbol{n}+\lambda\dot{\boldsymbol{n}}=-\lambda\kappa\boldsymbol{t}+\lambda'\boldsymbol{n}+\lambda\tau\boldsymbol{b}$, 比较系数得 $\lambda'=0$, $1=-\lambda\kappa$, $\lambda\tau=0$. $\lambda$ 常数, $\kappa=-1/\lambda$, $\tau\equiv0$; 由 $\tau\equiv0$ 为平面曲线, $\kappa$ 正常数, 是半径 $1/|\lambda|$ 的圆."
),
(
r"dgeo::hw::1",
r"反向等距变换 $\det T=-1$ 下, 曲线的弧长, 曲率, 挠率怎样变?",
r"$\tilde{\boldsymbol{r}}=T\boldsymbol{r}+P$, $T$ 保内积与长度.<br><br>"
r"弧长: $|\tilde{\boldsymbol{r}}'|=|T\boldsymbol{r}'|=|\boldsymbol{r}'|$, 同一弧长参数.<br><br>"
r"曲率: $\tilde{\boldsymbol{t}}=T\boldsymbol{t}$, $\tilde{\kappa}=|\dot{\tilde{\boldsymbol{t}}}|=|T\dot{\boldsymbol{t}}|=|\dot{\boldsymbol{t}}|=\kappa$.<br><br>"
r"挠率: 混合积 $(T\boldsymbol{r}',T\boldsymbol{r}'',T\boldsymbol{r}''')=\det T\cdot(\boldsymbol{r}',\boldsymbol{r}'',\boldsymbol{r}''')=-(\boldsymbol{r}',\boldsymbol{r}'',\boldsymbol{r}''')$, 而 $w=|\boldsymbol{r}'\wedge\boldsymbol{r}''|$ 不变, 故 $\tilde{\tau}=-\tau$."
),

# ==================== week2 曲线论续 ====================
(
r"dgeo::hw::1",
r"副法向量积分曲线 $\tilde{\boldsymbol{r}}(s)=\int_0^s\boldsymbol{b}(u)du$: 为什么 $s$ 是弧长参数, 且 $\tilde\kappa=\tau$, $\tilde\tau=\kappa$?",
r"$\tilde{\boldsymbol{r}}'=\boldsymbol{b}$ 为单位向量, 故 $|\tilde{\boldsymbol{r}}'|\equiv1$, $s$ 是弧长参数; $\tilde{\boldsymbol{t}}=\boldsymbol{b}$.<br><br>"
r"$\dot{\tilde{\boldsymbol{t}}}=\dot{\boldsymbol{b}}=-\tau\boldsymbol{n}$, 由 $\tau>0$ 得 $\tilde{\kappa}=|\dot{\tilde{\boldsymbol{t}}}|=\tau$, $\tilde{\boldsymbol{n}}=-\boldsymbol{n}$. 副法向 $\tilde{\boldsymbol{b}}=\tilde{\boldsymbol{t}}\wedge\tilde{\boldsymbol{n}}=\boldsymbol{b}\wedge(-\boldsymbol{n})=\boldsymbol{t}$; 求导 $\dot{\tilde{\boldsymbol{b}}}=\dot{\boldsymbol{t}}=\kappa\boldsymbol{n}$, 而 Frenet 方程给 $\dot{\tilde{\boldsymbol{b}}}=-\tilde{\tau}\tilde{\boldsymbol{n}}=\tilde{\tau}\boldsymbol{n}$, 比较得 $\tilde{\tau}=\kappa$."
),
(
r"dgeo::hw::1",
r"切线像 $\tilde{\boldsymbol{r}}=\boldsymbol{t}(s)$ 的曲率, 挠率公式是什么?",
r"$\frac{d\tilde{\boldsymbol{r}}}{ds}=\kappa\boldsymbol{n}$, 切线像弧长 $\tilde{s}$ 满足 $d\tilde{s}/ds=\kappa$, 单位切向 $\tilde{\boldsymbol{t}}=\boldsymbol{n}$. 记 $\lambda=\tau/\kappa$, $\frac{d\tilde{\boldsymbol{t}}}{d\tilde{s}}=\frac1\kappa(-\kappa\boldsymbol{t}+\tau\boldsymbol{b})=-\boldsymbol{t}+\lambda\boldsymbol{b}$.<br><br>"
r"曲率 $\tilde{\kappa}=|\frac{d\tilde{\boldsymbol{t}}}{d\tilde{s}}|=\sqrt{1+\lambda^2}$; 单位法向 $\tilde{\boldsymbol{n}}=(-\boldsymbol{t}+\lambda\boldsymbol{b})/\sqrt{1+\lambda^2}$, 副法向 $\tilde{\boldsymbol{b}}=(\boldsymbol{b}+\lambda\boldsymbol{t})/\sqrt{1+\lambda^2}$. 对 $\tilde{\boldsymbol{b}}$ 求导并与 $-\tilde{\tau}\tilde{\boldsymbol{n}}$ 比较, 得 $\tilde\tau=\frac1\kappa\cdot\frac{\lambda'}{1+\lambda^2}$."
),
(
r"dgeo::hw::1",
r"曲率作为切线距离的二阶逼近: $\lim_{P\to P_0}\frac{2d(P,l)}{d^2(P_0,P)}=\kappa(P_0)$ 怎么证?",
r"弧长参数, $P_0=\boldsymbol{r}(0)$, $l$ 是过 $P_0$ 方向 $\boldsymbol{t}(0)$ 的切线; 点到直线距离 $d(P,l)=|(\boldsymbol{r}(s)-\boldsymbol{r}(0))\wedge\boldsymbol{t}(0)|$.<br><br>"
r"Taylor 展开 $\boldsymbol{r}(s)=\boldsymbol{r}(0)+s\boldsymbol{t}(0)+\frac{s^2}{2}\kappa(0)\boldsymbol{n}(0)+O(s^3)$; 叉积中 $\boldsymbol{t}\wedge\boldsymbol{t}=0$, $\boldsymbol{n}\wedge\boldsymbol{t}=-\boldsymbol{b}$, 得 $d(P,l)=\frac{s^2}{2}\kappa(0)+O(s^3)$. 又 $d(P_0,P)=s+O(s^2)$, 故 $d^2(P_0,P)=s^2+O(s^3)$, 比值趋于 $\kappa(0)$."
),
(
r"dgeo::hw::1",
r"满足 $\tau=c\kappa$ ($c$ 常数, $\kappa>0$) 的曲线是什么? 怎么证?",
r"是一般螺旋线 (切线与固定方向成定角). 令 $\boldsymbol{v}=c\boldsymbol{t}+\boldsymbol{b}$, 沿弧长求导并代入 $\tau=c\kappa$: $\dot{\boldsymbol{v}}=c\kappa\boldsymbol{n}-\tau\boldsymbol{n}=\boldsymbol0$, 故 $\boldsymbol{v}$ 为常向量. 又 $\lang\boldsymbol{t},\boldsymbol{v}\rang=c\lang\boldsymbol{t},\boldsymbol{t}\rang+\lang\boldsymbol{t},\boldsymbol{b}\rang=c$, 即切线与固定方向 $\boldsymbol{v}$ 夹角恒定."
),
(
r"dgeo::hw::1",
r"沿曲线的旋转向量 (Darboux 向量) 是什么, 为什么?",
r"设 $\boldsymbol{v}=\alpha\boldsymbol{t}+\beta\boldsymbol{n}+\gamma\boldsymbol{b}$ 使 $\dot{\boldsymbol{e}}=\boldsymbol{v}\wedge\boldsymbol{e}$ 对 $\boldsymbol{e}=\boldsymbol{t},\boldsymbol{n},\boldsymbol{b}$ 成立. 由 $\boldsymbol{v}\wedge\boldsymbol{t}=\dot{\boldsymbol{t}}=\kappa\boldsymbol{n}=-\beta\boldsymbol{b}+\gamma\boldsymbol{n}$, 得 $\beta=0$, $\gamma=\kappa$; 由 $\boldsymbol{v}\wedge\boldsymbol{b}=\dot{\boldsymbol{b}}=-\tau\boldsymbol{n}=-\alpha\boldsymbol{n}$, 得 $\alpha=\tau$. 故 $\boldsymbol{v}=\tau\boldsymbol{t}+\kappa\boldsymbol{b}$."
),
(
r"dgeo::hw::1",
r"怎样判定两条曲线合同? 题中两条曲线为什么合同?",
r"两曲线合同即相差一个等距变换; 由曲线基本定理, 只需二者曲率, 挠率分别相同.<br><br>"
r"分别按 $\kappa=w/v^3$, $\tau=(\boldsymbol{r}',\boldsymbol{r}'',\boldsymbol{r}''')/w^2$ 计算: 第一条 $v^2=8$, $w^2=32$, 混合积 $=-8$, 得 $\kappa=1/4$, $\tau=-1/4$; 第二条 $\tilde{v}^2=2$, $\tilde{w}^2=1/2$, 混合积 $=-1/8$, 同样得 $\tilde{\kappa}=1/4$, $\tilde{\tau}=-1/4$. 二者 $\kappa,\tau$ 相同, 故合同."
),
(
r"dgeo::hw::1",
r"Fáry–Milnor: 非平凡纽结全曲率 $\int\kappa{}ds>4\pi$. 是否存在统一的 $\epsilon>0$ 使下界 $4\pi+\epsilon$?",
r"不存在. 全体非平凡纽结全曲率的下确界恰为 $4\pi$, 被任意接近而不取到. 若存在 $\epsilon>0$ 使一切纽结满足 $\int\kappa{}ds\ge4\pi+\epsilon$, 则可取一个 $\delta<\epsilon$ 的纽结, 得 $\int\kappa{}ds<4\pi+\delta<4\pi+\epsilon$, 矛盾."
),

# ==================== week4 曲面基本形式 ====================
(
r"dgeo::hw::2",
r"椭球面, 单叶双曲面, 椭圆抛物面的参数表达式各是什么?",
r"椭球面 $\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$: $\boldsymbol{r}(u,v)=(a\sin{}u\cos{}v,b\sin{}u\sin{}v,c\cos{}u)$, $u\in(0,\pi)$.<br><br>"
r"单叶双曲面 $\frac{x^2}{a^2}+\frac{y^2}{b^2}-\frac{z^2}{c^2}=1$: $\boldsymbol{r}(u,v)=(a\cosh{}u\cos{}v,b\cosh{}u\sin{}v,c\sinh{}u)$.<br><br>"
r"椭圆抛物面 $z=\frac{x^2}{a^2}+\frac{y^2}{b^2}$: $\boldsymbol{r}(u,v)=(u,v,\frac{u^2}{a^2}+\frac{v^2}{b^2})$."
),
(
r"dgeo::hw::2",
r"椭球面 $r=(a\sin{}u\cos{}v,b\sin{}u\sin{}v,c\cos{}u)$ 的第一基本形式?",
r"$\boldsymbol{r}_u=(a\cos{}u\cos{}v,b\cos{}u\sin{}v,-c\sin{}u)$, $\boldsymbol{r}_v=(-a\sin{}u\sin{}v,b\sin{}u\cos{}v,0)$.<br><br>"
r"$g_{11}=(a^2\cos^2v+b^2\sin^2v)\cos^2u+c^2\sin^2u$, $g_{12}=(b^2-a^2)\sin{}u\cos{}u\sin{}v\cos{}v$, $g_{22}=(a^2\sin^2v+b^2\cos^2v)\sin^2u$; $\mathrm{I}=g_{11}du^2+2g_{12}dudv+g_{22}dv^2$."
),
(
r"dgeo::hw::2",
r"求两曲面第一基本形式: (1) $r=(u\cos{}v,u\sin{}v,bv)$; (2) $r=(a(u+v),b(u-v),u^2+v^2)$.",
r"(1) $\boldsymbol{r}_u=(\cos{}v,\sin{}v,0)$, $\boldsymbol{r}_v=(-u\sin{}v,u\cos{}v,b)$, 得 $g_{11}=1$, $g_{12}=0$, $g_{22}=u^2+b^2$, $\mathrm{I}=du^2+(u^2+b^2)dv^2$.<br><br>"
r"(2) $\boldsymbol{r}_u=(a,b,2u)$, $\boldsymbol{r}_v=(a,-b,2v)$, 得 $g_{11}=a^2+b^2+4u^2$, $g_{12}=a^2-b^2+4uv$, $g_{22}=a^2+b^2+4v^2$, $\mathrm{I}=g_{11}du^2+2g_{12}dudv+g_{22}dv^2$."
),
(
r"dgeo::hw::2",
r"函数图 $z=f(x,y)$ 的第一基本形式?",
r"参数 $\boldsymbol{r}(x,y)=(x,y,f(x,y))$, $\boldsymbol{r}_x=(1,0,f_x)$, $\boldsymbol{r}_y=(0,1,f_y)$; $g_{11}=1+f_x^2$, $g_{12}=f_xf_y$, $g_{22}=1+f_y^2$, $\mathrm{I}=(1+f_x^2)dx^2+2f_xf_y{}dxdy+(1+f_y^2)dy^2$."
),
(
r"dgeo::hw::2",
r"参数变换后 $r_u\wedge r_v$ 与 $r_x\wedge r_y$ 的指向是否相同?",
r"不一定相同, 由参数变换 Jacobi 行列式符号决定. 换元 $u=u(x,y)$, $v=v(x,y)$ 展开叉积得 $\boldsymbol{r}_x\wedge\boldsymbol{r}_y=\det{}J\cdot\boldsymbol{r}_u\wedge\boldsymbol{r}_v$, $J=\partial(u,v)/\partial(x,y)$; $\det J>0$ 同向, $<0$ 反向."
),
(
r"dgeo::hw::2",
r"求两曲面第二基本形式: (1) $r=(u\cos{}v,u\sin{}v,bv)$; (2) $r=(a(u+v),b(u-v),u^2+v^2)$.",
r"(1) $\boldsymbol{r}_u\wedge\boldsymbol{r}_v=(b\sin{}v,-b\cos{}v,u)$, $|\cdot|=\sqrt{b^2+u^2}$; $\boldsymbol{r}_{uu}=0$, $\boldsymbol{r}_{uv}=(-\sin{}v,\cos{}v,0)$, $\boldsymbol{r}_{vv}=(-u\cos{}v,-u\sin{}v,0)$. 得 $b_{11}=0$, $b_{12}=-b/\sqrt{b^2+u^2}$, $b_{22}=0$, $\mathrm{II}=-\frac{2b}{\sqrt{b^2+u^2}}dudv$.<br><br>"
r"(2) 记 $\Delta=\sqrt{b^2(u+v)^2+a^2(u-v)^2+a^2b^2}$; $\boldsymbol{r}_{uu}=\boldsymbol{r}_{vv}=(0,0,2)$, $\boldsymbol{r}_{uv}=0$, 得 $b_{11}=b_{22}=-2ab/\Delta$, $b_{12}=0$, $\mathrm{II}=-\frac{2ab}{\Delta}(du^2+dv^2)$."
),
(
r"dgeo::hw::2",
r"函数图 $z=f(x,y)$ 的第二基本形式?",
r"$\boldsymbol{r}_x\wedge\boldsymbol{r}_y=(-f_x,-f_y,1)$, $|\cdot|=\sqrt{1+f_x^2+f_y^2}=:W$; 二阶偏导 $\boldsymbol{r}_{xx}=(0,0,f_{xx})$, $\boldsymbol{r}_{xy}=(0,0,f_{xy})$, $\boldsymbol{r}_{yy}=(0,0,f_{yy})$. 得 $b_{11}=f_{xx}/W$, $b_{12}=f_{xy}/W$, $b_{22}=f_{yy}/W$, $\mathrm{II}=\frac{f_{xx}dx^2+2f_{xy}dxdy+f_{yy}dy^2}{W}$."
),
(
r"dgeo::hw::2",
r"单位球面三种参数化 (球坐标, 上半球图, 球极投影) 的切空间, 法向与 $I,II$ 各是什么?",
r"通用: 由 $|\boldsymbol{r}|^2=1$ 求偏导得 $\lang\boldsymbol{r}_\alpha,\boldsymbol{r}\rang=0$, 故法向平行于 $\boldsymbol{r}$, $n=\sigma\boldsymbol{r}$; 又 $\lang\boldsymbol{r}_{\alpha\beta},\boldsymbol{r}\rang=-g_{\alpha\beta}$, 故 $b_{\alpha\beta}=\sigma\lang\boldsymbol{r}_{\alpha\beta},\boldsymbol{r}\rang=-\sigma{}g_{\alpha\beta}$, 即 $\mathrm{II}=-\sigma\mathrm{I}$.<br><br>"
r"球坐标 $\boldsymbol{r}=(\sin\phi\cos\theta,\sin\phi\sin\theta,\cos\phi)$: $n=-\boldsymbol{r}$, $\mathrm{I}=\sin^2\phi{}d\theta^2+d\phi^2$, $\mathrm{II}=\mathrm{I}$.<br><br>"
r"上半球图 $z=\sqrt{1-x^2-y^2}$: $n=\boldsymbol{r}$, $\mathrm{I}=\frac{(1-y^2)dx^2+2xy{}dxdy+(1-x^2)dy^2}{1-x^2-y^2}$, $\mathrm{II}=\mathrm{I}$.<br><br>"
r"球极投影 $\boldsymbol{r}=(2u,2v,u^2+v^2-1)/(1+u^2+v^2)$: $n=-\boldsymbol{r}$, $\mathrm{I}=\frac{4(du^2+dv^2)}{(1+u^2+v^2)^2}$, $\mathrm{II}=\mathrm{I}$."
),

# ==================== week5 曲率 ====================
(
r"dgeo::hw::3",
r"函数图 $z=f(x,y)$ 的 $I,II$, 平均曲率 $H$ 与 Gauss 曲率 $K$ 怎么写?",
r"$g_{11}=1+f_x^2$, $g_{12}=f_xf_y$, $g_{22}=1+f_y^2$; $W=\sqrt{1+f_x^2+f_y^2}$, $b_{11}=f_{xx}/W$, $b_{12}=f_{xy}/W$, $b_{22}=f_{yy}/W$.<br><br>"
r"$K=\frac{f_{xx}f_{yy}-f_{xy}^2}{(1+f_x^2+f_y^2)^2}$.<br><br>"
r"$H=\frac{(1+f_y^2)f_{xx}-2f_xf_yf_{xy}+(1+f_x^2)f_{yy}}{2(1+f_x^2+f_y^2)^{3/2}}$."
),
(
r"dgeo::hw::3",
r"旋转曲面 $x^2+y^2-f(z)=0$ 在原点处法曲率为什么是常数?",
r"记 $\Phi=x^2+y^2-f(z)$, $\nabla\Phi(0)=(0,0,-f'(0))\ne0$, 由隐函数定理原点邻近为图 $z=f^{-1}(x^2+y^2)$. 一阶偏导 $z_x=2x/f'(z)$, $z_y=2y/f'(z)$ 在原点为零, 故原点处 $\mathrm{I}=dx^2+dy^2$; 二阶 $z_{xx}=2/f'(0)$, $z_{yy}=2/f'(0)$, $z_{xy}=0$, 故 $\mathrm{II}=\frac{2}{f'(0)}(dx^2+dy^2)=\frac{2}{f'(0)}\mathrm{I}$.<br><br>"
r"法曲率 $k_n=\mathrm{II}/\mathrm{I}=2/f'(0)$ 与切方向无关, 为常数."
),
(
r"dgeo::hw::3",
r"隐函数型曲面 $F(x,y,z)=0$ 的 $I,II,H,K$ 怎样确定?",
r"在 $F_z\ne0$ 邻域由隐函数定理写成图 $z=z(x,y)$, $z_x=-F_x/F_z$, $z_y=-F_y/F_z$, 二阶 $z_{ij}=-\frac1{F_z}(F_{ij}+F_{zi}z_j+F_{zj}z_i+F_{zz}z_iz_j)$.<br><br>"
r"代入函数图公式即可: $g_{11}=1+z_x^2$, $g_{12}=z_xz_y$, $g_{22}=1+z_y^2$; $K=\frac{z_{xx}z_{yy}-z_{xy}^2}{(1+z_x^2+z_y^2)^2}$, $H=\frac{(1+z_y^2)z_{xx}-2z_xz_yz_{xy}+(1+z_x^2)z_{yy}}{2(1+z_x^2+z_y^2)^{3/2}}$."
),
(
r"dgeo::hw::3",
r"平行曲面 $S_\lambda: r_\lambda=r+\lambda{}n$: (1) 对应点切平面为什么平行? (2) $K_\lambda,H_\lambda$ 公式?",
r"(1) $\boldsymbol{n}_\alpha$ 是切向量, 求导得 $\boldsymbol{r}_{\lambda,\alpha}=\boldsymbol{r}_\alpha+\lambda\boldsymbol{n}_\alpha$, 两端都是切向量, 故切空间相同, 切平面平行.<br><br>"
r"(2) 取单位正交主方向基, $W(\boldsymbol{r}_\alpha)=k_\alpha\boldsymbol{r}_\alpha$, $\boldsymbol{n}_\alpha=-k_\alpha\boldsymbol{r}_\alpha$, 故 $\boldsymbol{r}_{\lambda,\alpha}=(1-\lambda{}k_\alpha)\boldsymbol{r}_\alpha$; 算得 $b_{11,\lambda}=k_1(1-\lambda{}k_1)$, $b_{22,\lambda}=k_2(1-\lambda{}k_2)$, $b_{12,\lambda}=0$, 主曲率 $k_\alpha^\lambda=k_\alpha/(1-\lambda{}k_\alpha)$.<br><br>"
r"$K_\lambda=\frac{K}{1-2\lambda{}H+\lambda^2K}$, $H_\lambda=\frac{H-\lambda{}K}{1-2\lambda{}H+\lambda^2K}$."
),
(
r"dgeo::hw::3",
r"Scherk 曲面: 若 $z=f(x)+g(y)$ 是极小曲面, 形状是什么?",
r"代入函数图 $H$ 式, 极小条件 $(1+g'^2)f''+(1+f'^2)g''\equiv0$. 分离变量 $\frac{f''}{1+(f')^2}=-\frac{g''}{1+(g')^2}$, 左端只含 $x$, 右端只含 $y$, 同为常数 $c$.<br><br>"
r"由 $\frac{d}{dx}\arctan(f')=\frac{f''}{1+(f')^2}$, 积分得 $f'=\tan(cx+\alpha)$, $f=-\frac1c\ln|\cos(cx+\alpha)|+C_1$; 同理 $g'=\tan(-cy+\beta)$, $g=\frac1c\ln|\cos(cy-\beta)|+C_2$. 平移自变量后 $z=\frac1c\ln\frac{\cos(c\bar{y})}{\cos(c\bar{x})}+C$."
),
(
r"dgeo::hw::3",
r"正螺面 $r=(u\cos{}v,u\sin{}v,bv)$ 为什么是极小曲面? 直纹极小曲面有哪几种?",
r"$\boldsymbol{r}_u=(\cos{}v,\sin{}v,0)$, $\boldsymbol{r}_v=(-u\sin{}v,u\cos{}v,b)$, $g_{11}=1$, $g_{12}=0$, $g_{22}=u^2+b^2$; $b_{11}=0$, $b_{12}=-b/\sqrt{b^2+u^2}$, $b_{22}=0$. 故 $2H=\operatorname{tr}(g^{-1}b)=0$, $H\equiv0$, 正螺面是极小曲面.<br><br>"
r"直纹极小曲面只有平面与正螺面: 柱面情形 $l'\equiv0$, 由 $H\equiv0$ 退化为平面一部分; 非柱面情形由 $H\equiv0$ 若退化则平面, 否则正是正螺面."
),
(
r"dgeo::hw::3",
r"(1) 曲面面积定义为什么与参数选取无关? (2) Gauss 映射下为什么 $K=\lim_{\delta\to0}\mathrm{Area}(\tilde r(B_\delta))/\mathrm{Area}(r(B_\delta))$?",
r"(1) 面积微元 $|r_u\wedge{}r_v|dudv=\sqrt{g_{11}g_{22}-g_{12}^2}dudv$, $g_{\alpha\beta}$ 是第一基本形式元素, 与参数选取无关, 故面积不变.<br><br>"
r"(2) 由 Weingarten 变换 $\boldsymbol{n}_\alpha=-W(\boldsymbol{r}_\alpha)$, $\boldsymbol{n}_1\wedge\boldsymbol{n}_2=\det(g^{-1}b)\boldsymbol{r}_1\wedge\boldsymbol{r}_2=K\boldsymbol{r}_1\wedge\boldsymbol{r}_2$. $K\ne0$ 时 $\boldsymbol{n}_1,\boldsymbol{n}_2$ 线性无关, Gauss 映射局部正则; 像面积 $=\int_{B_\delta}K|\boldsymbol{r}_1\wedge\boldsymbol{r}_2|dudv$, 原像面积 $=\int_{B_\delta}|\boldsymbol{r}_1\wedge\boldsymbol{r}_2|dudv$, 比值由积分中值趋于 $K(p_0)$."
),

# ==================== week6 Christoffel / Codazzi ====================
(
r"dgeo::hw::2",
r"证明两恒等式: (1) $g^{\alpha\beta}g_{\alpha\beta}=2$; (2) $\partial_\alpha\ln\sqrt{g}=\Gamma^1{}_{1\alpha}+\Gamma^2{}_{2\alpha}$, $g=\det g_{\alpha\beta}$.",
r"(1) 二维下 $g^{\alpha\beta}g_{\alpha\beta}=\sum_{\alpha,\beta}g^{\alpha\beta}g_{\alpha\beta}=2$.<br><br>"
r"(2) $\ln\sqrt{g}=\frac12\ln{}g$, 对 $g$ 求偏导并用逆矩阵分量 $g^{11}=g_{22}/g$, $g^{12}=-g_{12}/g$, $g^{22}=g_{11}/g$, 得 $\frac1{2g}\partial_\alpha{}g=\frac12g^{\xi\beta}\partial_\alpha{}g_{\xi\beta}$. 由 $\partial_\alpha{}g_{\xi\beta}=\Gamma_{\xi\alpha\beta}+\Gamma_{\beta\alpha\xi}$ 与 $\Gamma_{\alpha\beta\tau}=g_{\gamma\tau}\Gamma^\gamma{}_{\alpha\beta}$, 化简为 $\frac12(2\Gamma^\beta{}_{\alpha\beta})=\Gamma^1{}_{1\alpha}+\Gamma^2{}_{2\alpha}$."
),
(
r"dgeo::hw::2",
r"参数变换下 $g_{\alpha\beta},b_{\alpha\beta}$ 与 Christoffel 符号怎样变换?",
r"记 $a^\alpha_i=\partial{}u^\alpha/\partial\tilde{u}^i$, $\tilde{a}^i_\alpha=\partial\tilde{u}^i/\partial{}u^\alpha$. 链式法则 $\boldsymbol{r}_{\tilde{u}^i}=a^\alpha_i\boldsymbol{r}_\alpha$, 故 $\tilde{g}_{ij}=g_{\alpha\beta}a^\alpha_i a^\beta_j$; 二阶求导代入 Gauss 公式, 法向系数给出 $\tilde{b}_{ij}=b_{\alpha\beta}a^\alpha_i a^\beta_j$; 矩阵式 $\tilde{G}=A^\top{}GA$, 逆矩阵给 $g^{\alpha\beta}=\tilde{g}^{ij}a^\alpha_i a^\beta_j$.<br><br>"
r"Christoffel 符号不按张量法则变换, 多出二阶导数项: $\tilde\Gamma^k{}_{ij}=\Gamma^\gamma{}_{\alpha\beta}a^\alpha_i a^\beta_j\tilde{a}^k_\gamma+\frac{\partial{}a^\alpha_i}{\partial\tilde{u}^j}\tilde{a}^k_\alpha$."
),
(
r"dgeo::hw::2",
r"证明平均曲率张量表达式 $H=\frac12b_{\alpha\beta}g^{\beta\alpha}$.",
r"$W$ 在自然基下系数矩阵为 $g^{-1}b$, 其迹 $\operatorname{tr}(g^{-1}b)=b^\gamma{}_\gamma=b_{\gamma\xi}g^{\xi\gamma}=b_{\alpha\beta}g^{\beta\alpha}$. 又 $\operatorname{tr}(g^{-1}b)=k_1+k_2=2H$, 故 $H=\frac12\operatorname{tr}(g^{-1}b)=\frac12b_{\alpha\beta}g^{\beta\alpha}$."
),
(
r"dgeo::hw::2",
r"$\mathrm{I}=du^2+\rho^2(u,v)dv^2$ 的 Christoffel 符号?",
r"$g_{11}=1$, $g_{12}=0$, $g_{22}=\rho^2$; $g^{11}=1$, $g^{12}=0$, $g^{22}=1/\rho^2$; 偏导 $\partial_1g_{22}=2\rho\rho_u$, $\partial_2g_{22}=2\rho\rho_v$.<br><br>"
r"$\Gamma^1{}_{11}=0$, $\Gamma^1{}_{12}=0$, $\Gamma^1{}_{22}=-\rho\rho_u$; $\Gamma^2{}_{11}=0$, $\Gamma^2{}_{12}=\Gamma^2{}_{21}=\rho_u/\rho$, $\Gamma^2{}_{22}=\rho_v/\rho$."
),
(
r"dgeo::hw::2",
r"函数图 $z=f(x,y)$ 的 Christoffel 符号?",
r"记 $p=f_u$, $q=f_v$, $r_0=f_{uu}$, $s_0=f_{uv}$, $t_0=f_{vv}$, $W^2=1+p^2+q^2$. $g_{11}=1+p^2$, $g_{12}=pq$, $g_{22}=1+q^2$; $g^{11}=(1+q^2)/W^2$, $g^{12}=-pq/W^2$, $g^{22}=(1+p^2)/W^2$.<br><br>"
r"结果: $\Gamma^1{}_{11}=pr_0/W^2$, $\Gamma^1{}_{12}=ps_0/W^2$, $\Gamma^1{}_{22}=pt_0/W^2$; $\Gamma^2{}_{11}=qr_0/W^2$, $\Gamma^2{}_{12}=qs_0/W^2$, $\Gamma^2{}_{22}=qt_0/W^2$."
),
(
r"dgeo::hw::4",
r"Codazzi 方程的低指标形式与高指标形式为什么等价?",
r"记 $A_{\gamma\alpha\beta}:=\partial_\gamma{}b_{\alpha\beta}-\Gamma^\sigma{}_{\alpha\gamma}b_{\sigma\beta}-\Gamma^\sigma{}_{\beta\gamma}b_{\alpha\sigma}$. 由 $b_{\alpha\beta}$ 对称与 $\Gamma$ 对称, $A$ 关于后两个下标恒对称; 低指标方程 (2-1) 等价于 $A$ 关于第一, 第三下标对称.<br><br>"
r"对 $g^{\tau\xi}g_{\xi\nu}=\delta^\tau{}_\nu$ 求偏导, 用乘积法则展开 $b^\xi{}_\alpha=b_{\alpha\tau}g^{\tau\xi}$ 的导数, 得高指标左端 $=g^{\xi\tau}(A_{\beta\alpha\tau}-A_{\alpha\beta\tau})$; $g^{\xi\tau}$ 可逆, 故高指标方程等价于 $A$ 关于前两个下标对称. 后两下标已对称, 两形式等价."
),

# ==================== week7 基本方程 / 特殊曲面 ====================
(
r"dgeo::hw::4",
r"正交曲率线网下 Codazzi 方程化简为什么 $\partial_2b_{11}=H\partial_2g_{11}$, $\partial_1b_{22}=H\partial_1g_{22}$?",
r"曲率线网 $g_{12}=0$, $b_{12}=0$, $b_{11}=k_1g_{11}$, $b_{22}=k_2g_{22}$; 逆矩阵对角. 取 Codazzi 的 $(1,1,2)$ 分量: $\partial_2b_{11}+\Gamma^2{}_{11}b_{22}-\Gamma^1{}_{12}b_{11}=0$, 代入 $\Gamma^2{}_{11}=-\partial_2g_{11}/(2g_{22})$, $\Gamma^1{}_{12}=\partial_2g_{11}/(2g_{11})$, 得 $(\partial_2k_1)g_{11}=\frac{k_2-k_1}{2}\partial_2g_{11}$.<br><br>"
r"故 $\partial_2b_{11}=(\partial_2k_1)g_{11}+k_1\partial_2g_{11}=\frac{k_1+k_2}{2}\partial_2g_{11}=H\partial_2g_{11}$; 同法取 $(2,2,1)$ 分量得 $\partial_1b_{22}=H\partial_1g_{22}$."
),
(
r"dgeo::hw::4",
r"常平均曲率曲面: 非全脐时 $I,II$ 可写成什么形式?",
r"非脐点邻域取曲率线网参数, $k_1=H+\epsilon$, $k_2=H-\epsilon$, $\epsilon=(k_1-k_2)/2\ne0$. Codazzi 化简给出 $\partial_2(\epsilon{}g_{11})=0$, $\partial_1(\epsilon{}g_{22})=0$, 即 $\epsilon{}g_{11}=\phi(u)$, $\epsilon{}g_{22}=\psi(v)$.<br><br>"
r"单变量重参数化 $\tilde{u}=\int\sqrt{\phi(u)}du$, $\tilde{v}=\int\sqrt{\psi(v)}dv$, 使 $\tilde{g}_{11}=\tilde{g}_{22}=1/\epsilon$, 记 $\lambda=1/\epsilon>0$, 则 $\mathrm{I}=\lambda(d\tilde{u}^2+d\tilde{v}^2)$.<br><br>"
r"主曲率不变, $\tilde{b}_{11}=(H+\epsilon)/\epsilon=1+\lambda{}H$, $\tilde{b}_{22}=(H-\epsilon)/\epsilon=-(1-\lambda{}H)$, 故 $\mathrm{II}=(1+\lambda{}H)d\tilde{u}^2-(1-\lambda{}H)d\tilde{v}^2$."
),
(
r"dgeo::hw::4",
r"$I,II$ 系数全为常数的曲面为什么是平面或圆柱面?",
r"$g_{\alpha\beta}$ 常数使 $\Gamma^\gamma{}_{\alpha\beta}=0$; 代入 Gauss 方程得 $b_{\alpha\beta}b_{\gamma\epsilon}=b_{\alpha\gamma}b_{\beta\epsilon}$, 取 $(1,1,2,2)$ 得 $b_{11}b_{22}=b_{12}^2$, 即 $\det B=0$, $K=0$.<br><br>"
r"$B=0$ 时处处平点, 全脐且 $K=0$, 是平面. $B\ne0$ 则 $\operatorname{rank}B=1$, 取常值零特征方向, 常参数变换后 $b_{1\beta}=0$; 运动方程 $\partial_\beta\boldsymbol{r}_1=b_{1\beta}\boldsymbol{n}=0$, 故 $\boldsymbol{r}_1=\boldsymbol{\xi}$ 为常向量, 积分 $\boldsymbol{r}=\boldsymbol{c}(v)+u\boldsymbol{\xi}$, 直母线平行, 是柱面. 准线 $\boldsymbol{c}$ 落在与 $\boldsymbol{\xi}$ 垂直平面内, $\tau_c=0$ 且 $|\boldsymbol{c}'|,|\boldsymbol{c}''|$ 常数, 曲率常数, 准线为圆."
),
(
r"dgeo::hw::4",
r"两二次微分式能否作为 $I,II$: (1) $\phi=du^2+dv^2$, $\psi=du^2-dv^2$; (2) $\phi=du^2+\cos^2u{}dv^2$, $\psi=\cos^2u{}du^2+dv^2$?",
r"由曲面基本定理, 存在曲面当且仅当 $(g_{\alpha\beta}),(b_{\alpha\beta})$ 满足 Gauss-Codazzi 方程.<br><br>"
r"(1) $g_{\alpha\beta}$ 常数故 $\Gamma=0$, Gauss 方程化为 $b_{\alpha\beta}b_{\gamma\epsilon}=b_{\alpha\gamma}b_{\beta\epsilon}$; 取 $(1,1,2,2)$ 得 $b_{11}b_{22}=b_{12}^2$, 代入 $1\cdot(-1)=0$, 矛盾, 不存在.<br><br>"
r"(2) 算得 $\Gamma^1{}_{22}=\cos{}u\sin{}u$, $\Gamma^2{}_{12}=-\tan{}u$; 代入 Codazzi 的 $(2,2,1)$ 分量, 得 $\sin{}u(\cos^4u+1)/\cos{}u$ 在 $\sin{}u\ne0$ 处非零, 与 Codazzi 矛盾, 不存在."
),
(
r"dgeo::hw::4",
r"隐式曲面 $F(x,y,z)=0$ 的 Gauss 曲率公式?",
r"先写成图 $z=z(x,y)$, $p=z_x=-F_x/F_z$, $q=z_y=-F_y/F_z$, $W^2=1+p^2+q^2$; $K=(rt-s^2)/W^4$, 其中 $r,s,t$ 为二阶偏导. 代入 $F$ 的偏导并通分, 记 $\nabla{}F=(F_x,F_y,F_z)$, 得<br><br>"
r"$K=\frac{\Omega}{|\nabla{}F|^4}$, 分子 $\Omega=F_x^2(F_{yy}F_{zz}-F_{yz}^2)+F_y^2(F_{xx}F_{zz}-F_{xz}^2)+F_z^2(F_{xx}F_{yy}-F_{xy}^2)+2F_xF_y(F_{xz}F_{yz}-F_{xy}F_{zz})+2F_yF_z(F_{xy}F_{xz}-F_{yz}F_{xx})+2F_xF_z(F_{xy}F_{yz}-F_{xz}F_{yy})$."
),
(
r"dgeo::hw::4",
r"由 $\mathrm{I}=(1+u^2)du^2+u^2dv^2$, $\mathrm{II}=\frac1{\sqrt{1+u^2}}(du^2+u^2dv^2)$ 求曲面.",
r"读出 $g_{11}=1+u^2$, $g_{12}=0$, $g_{22}=u^2$, $b_{11}=1/\sqrt{1+u^2}$, $b_{22}=u^2/\sqrt{1+u^2}$. 两形式只依赖 $u$, 猜旋转面, 取母线 $x^2=u$, $x^3=\phi(u)$, $\boldsymbol{r}=(u\cos{}v,u\sin{}v,\phi(u))$.<br><br>"
r"由旋转面公式 $A=1+\phi'^2$, $g_{11}=1+\phi'^2$, $b_{11}=\phi''/\sqrt{A}$, $b_{22}=u\phi'/\sqrt{A}$. $g_{11}=1+u^2$ 给 $\phi'^2=u^2$, 取 $\phi'=u$; 此时 $b_{22}$ 自动满足, $b_{11}$ 以 $\phi''=1$ 代入也满足. 积分 $\phi=u^2/2$.<br><br>"
r"所求为旋转抛物面 $\boldsymbol{r}=(u\cos{}v,u\sin{}v,u^2/2)$; 由基本定理, 解在刚体运动与定向意义下唯一."
),
(
r"dgeo::hw::4",
r"$\phi=E\,du^2+G\,dv^2$, $\psi=\lambda\phi$ 可作为 $I,II$ 的条件? $E=G$ 时怎样解?",
r"(1) $b_{11}=\lambda{}E$, $b_{22}=\lambda{}G$, $b_{12}=0$. Codazzi 两分量分别给 $(\partial_2\lambda)E=0$, $(\partial_1\lambda)G=0$, 故 $\lambda\equiv$ 常数; Gauss 方程给 $K=\det b/\det g=\lambda^2$. 条件: $\lambda$ 常数, 且度量 $E\,du^2+G\,dv^2$ 的 Gauss 曲率恒为 $\lambda^2$.<br><br>"
r"(2) $E=G=f$, 记 $\rho=\sqrt f$, $\Psi=\ln\rho=\frac12\ln{}f$, 共形度量下 $K=-\Delta\Psi/f$; 条件 $K=\lambda^2$ 即 $\Delta\Psi=-\lambda^2e^{2\Psi}$, Liouville 方程. 取解析函数 $w(z)$, $f=\frac{4|w'(z)|^2}{\lambda^2(1+|w(z)|^2)^2}$; $w=z$ 得 $f=\frac{4}{\lambda^2(1+u^2+v^2)^2}$, 正是半径 $1/|\lambda|$ 球面球极投影参数."
),

# ==================== week8 等距 / 内蕴 ====================
(
r"dgeo::hw::7",
r"切映射链式法则: $d(\psi\circ\phi)_p=d\psi_{\phi(p)}\circ{}d\phi_p$ 怎么证?",
r"切映射按曲线定义: 取 $p$ 上过 $p$ 的曲线 $\alpha(t)$, $\alpha(0)=p$, $\alpha'(0)=v$, 规定 $d\phi_p(v)=(\phi\circ\alpha)'(0)$; 由链式法则该值只依赖 $v$ 且线性, 矩阵为 $J_\phi=(\partial\tilde{u}^\gamma/\partial{}u^\beta)$.<br><br>"
r"复合映射的参数表示 $\hat{u}^\alpha=\hat{u}^\alpha(\tilde{u}(u))$, 普通多元链式法则给 $\frac{\partial\hat{u}^\alpha}{\partial{}u^\beta}=\frac{\partial\hat{u}^\alpha}{\partial\tilde{u}^\gamma}\frac{\partial\tilde{u}^\gamma}{\partial{}u^\beta}$, 右端两因子依次是 $d\psi_{\phi(p)}$ 与 $d\phi_p$ 的矩阵元素, 逐元素说明矩阵等式成立."
),
(
r"dgeo::hw::7",
r"由第一基本形式求 Gauss 曲率: (1) $du^2+u^2dv^2$; (2) $du^2+\sin^2u{}dv^2$; (3) $(du^2+dv^2)/(c+u^2+v^2)^2$; (4) $du^2+2\cos\theta{}dudv+dv^2$.",
r"正交网公式 $K=-\frac1{\sqrt{g_{11}g_{22}}}[\partial_2(\frac{\partial_2\sqrt{g_{11}}}{\sqrt{g_{22}}})+\partial_1(\frac{\partial_1\sqrt{g_{22}}}{\sqrt{g_{11}}})]$.<br><br>"
r"(1) $g_{11}=1$, $g_{22}=u^2$, 两项均零, $K=0$.<br><br>"
r"(2) $g_{22}=\sin^2u$, $\partial_1\sqrt{g_{22}}=\cos{}u$, 得 $K=1$.<br><br>"
r"(3) 记 $\mu=1/(c+u^2+v^2)$, $g_{11}=g_{22}=\mu^2$; $\Delta\ln\mu=-4c\mu^2$, 得 $K=4c$.<br><br>"
r"(4) $g_{12}=\cos\theta\ne0$ 不适用正交公式; 换元 $\tilde{u}=u\sin\theta$, $w=v+u\cos\theta$, 化得 $\mathrm{I}=d\tilde{u}^2+dw^2$, 即平面直角度量, $K=0$."
),
(
r"dgeo::hw::7",
r"两曲面第一基本形式成比例 $\mathrm{I}=\lambda\tilde{\mathrm{I}}$ ($\lambda>0$ 常数), 曲率关系为什么是 $K=\frac1\lambda\tilde K$?",
r"$g_{\alpha\beta}=\lambda\tilde{g}_{\alpha\beta}$. 系数整体乘常数 $\lambda$ 时, $\Gamma$ 公式中分子的 $\lambda$ 与逆矩阵的 $\lambda^{-1}$ 相消, 故 Christoffel 符号不变. $R_{1212}$ 括号内只含 $\Gamma$ 及其偏导, 二者相同; 而 $g_{1\epsilon}=\lambda\tilde{g}_{1\epsilon}$, 故 $R_{1212}(\lambda\tilde g)=\lambda{}R_{1212}(\tilde g)$; 又 $\det(\lambda\tilde g)=\lambda^2\det(\tilde g)$. 代入 $K=-R_{1212}/\det g$, 得 $K=\frac1\lambda\tilde K$."
),
(
r"dgeo::hw::7",
r"两抛物面 $r=(au,bv,(au^2+bv^2)/2)$: (1) $ab=\tilde a\tilde b$ 时 $K$ 为何相等? (2) 等距条件?",
r"(1) 算得 $g_{11}=a^2(1+u^2)$, $g_{12}=abuv$, $g_{22}=b^2(1+v^2)$; $\det g=a^2b^2(1+u^2+v^2)^2$, $b_{11}=a/W$, $b_{12}=0$, $b_{22}=b/W$, $W=\sqrt{1+u^2+v^2}$, 故 $K=\frac{1}{ab(1+u^2+v^2)^2}$. 对应点参数相同, $ab=\tilde a\tilde b$ 时 $K=\tilde K$.<br><br>"
r"(2) 等距必要条件: $K$ 值域相同给 $ab=\tilde a\tilde b$; $K$ 等值线是参数圆, 等距保持其长度, 令 $\rho\to\infty$ 得 $|a-b|=|\tilde a-\tilde b|$. 两数乘积与差的绝对值相同, 故和相同, $\{a,b\}=\{\tilde a,\tilde b\}$. 充分性: $a=\tilde a,b=\tilde b$ 恒等; $a=\tilde b,b=\tilde a$ 经刚体交换 $x,y$ 等距."
),
(
r"dgeo::hw::8",
r"沿球面赤道平行移动的切向量怎样变化?",
r"赤道是大圆, 即测地线, 其单位切向 $\boldsymbol{t}$ 沿赤道平行. 取 $r(s)=(\cos{}s,\sin{}s,0)$, $\boldsymbol{n}=\boldsymbol{r}$, $\boldsymbol{e}_2=\boldsymbol{n}\wedge\boldsymbol{t}=(0,0,1)$ 为常向量; 普通方向导数为零, 故 $\boldsymbol{e}_2$ 也沿赤道平行, $\{\boldsymbol{t},\boldsymbol{e}_2\}$ 是平行正交基.<br><br>"
r"平行场 $v(s)=c\boldsymbol{t}(s)+d\boldsymbol{e}_2$, 系数 $c=\lang\boldsymbol{v},\boldsymbol{t}\rang$, $d=\lang\boldsymbol{v},\boldsymbol{e}_2\rang$ 由内积沿平行场恒定而为常数. 切向分量 $c\boldsymbol{t}$ 随赤道切向一起绕轴转动, 轴向分量 $d$ 保持常向量; 长度与夹角不变."
),
(
r"dgeo::hw::8",
r"单位切向量场 $v=r_1/\sqrt E$ 沿曲线平行的充要条件?",
r"$v^1=1/\sqrt E$, $v^2=0$. 平行方程组 $(V^\beta)'+V^\epsilon(u^\alpha)'\Gamma^\beta{}_{\alpha\epsilon}=0$ 给 $\beta=1$ 式与 $\beta=2$ 式 $\Gamma^2{}_{1\alpha}(u^\alpha)'=0$.<br><br>"
r"用 $\Gamma_{1\alpha1}=\frac12\partial_\alpha{}g_{11}$ 与 $g_{11}\Gamma^1{}_{1\alpha}=\frac12\partial_\alpha{}g_{11}-g_{12}\Gamma^2{}_{1\alpha}$ 代入 $\beta=1$ 式, 两个半偏导项相消, 只剩 $-g_{12}\Gamma^2{}_{1\alpha}(u^\alpha)'=0$. 故 $\beta=1$ 式被 $\beta=2$ 式蕴含, 充要条件即沿 $C$ 有 $\Gamma^2{}_{1\alpha}\frac{du^\alpha}{dt}=0$ (正交网时此式自动成立)."
),
(
r"dgeo::hw::7",
r"用绝妙定理判定: 单位球面, 圆柱面, 双曲抛物面 $z=x^2-y^2$ 为什么两两不等距?",
r"等距则对应点 $K$ 相等, 只需比较 $K$ 取值范围.<br><br>"
r"单位球面: 旋转面 $k_1=k_2=-1$, $K=1$ 处处.<br><br>"
r"圆柱面: $k_1=0$, $k_2=1$, $K=0$ 处处.<br><br>"
r"$z=x^2-y^2$: 图形式 $g_{11}=1+4u^2$, $g_{12}=-4uv$, $g_{22}=1+4v^2$; $b_{11}=2/W$, $b_{12}=0$, $b_{22}=-2/W$, 得 $K=-\frac{4}{(1+4u^2+4v^2)^2}<0$.<br><br>"
r"三者 $K$ 分别恒为 $1$, $0$, 负数, 不可能在对应点相等, 两两不等距."
),
(
r"dgeo::hw::7",
r"$S_1: r=(u\cos{}v,u\sin{}v,\log{}u)$ 与 $S_2: r=(u\cos{}v,u\sin{}v,v)$ 同 $K$ 却不等距, 为什么?",
r"$S_1$ 旋转面 $x^2=u$, $x^3=\log{}u$, 算得 $K_1=-\frac{1}{(1+u^2)^2}$; $S_2$ 直纹面 $g_{11}=1$, $g_{22}=1+u^2$, $b_{11}=0$, $b_{12}=-1/W$, $b_{22}=0$, 得 $K_2=-\frac{1}{(1+u^2)^2}$, 二者同 $K$.<br><br>"
r"不等距: $K$ 等值线是纬圆 $u=u_0$, $S_1$ 上长度 $\ell_1=2\pi{}u_0$, $S_2$ 上长度 $\ell_2=2\pi\sqrt{1+u_0^2}$; 由 $u_0^2>0$ 恒有 $\ell_1<\ell_2$. 等距保持曲线长度并把等值线送到等值线, 矛盾. 说明等距 $\Rightarrow K$ 相同, 反之不成立."
),

# ==================== week9 测地线 / 平行移动 ====================
(
r"dgeo::hw::6",
r"球面 $r=(a\cos{}u\cos{}v,a\cos{}u\sin{}v,a\sin{}u)$ 上: (1) 测地曲率 $k_g=\frac{d\theta}{ds}-\sin{}u\frac{dv}{ds}$; (2) 纬圆测地曲率?",
r"$g_{11}=a^2$, $g_{12}=0$, $g_{22}=a^2\cos^2u$, 正交网. 代入正交网测地曲率公式, $\partial_2g_{11}=0$, $\frac{\partial_1g_{22}}{2g_{22}\sqrt{g_{11}}}=-\frac{\sin{}u}{a\cos{}u}$; 又 $\cos\theta=a\dot{u}$, $\sin\theta=a\cos{}u\,\dot{v}$, 化简得 $k_g=\dot\theta-\sin{}u\,\dot{v}$.<br><br>"
r"纬圆 $u\equiv{}u_0$: $\theta\equiv\pi/2$, $\dot\theta=0$, $\dot{v}=1/(a\cos{}u_0)$, 故 $k_g=-\frac{\tan{}u_0}{a}$."
),
(
r"dgeo::hw::6",
r"旋转面 $r=(f(u)\cos{}v,f(u)\sin{}v,g(u))$ 上纬线的测地曲率?",
r"$g_{11}=A=(f')^2+(g')^2$, $g_{12}=0$, $g_{22}=f^2$. 纬线是 $v$ 线, $\theta\equiv\pi/2$, $\theta'=0$, $\sin\theta=1$, $\cos\theta=0$; $\partial_2g_{11}=0$, $\partial_1g_{22}=2ff'$. 代入正交网公式, $k_g=\frac{2ff'}{2f^2\sqrt{A}}=\frac{f'(u)}{f(u)\sqrt{(f')^2+(g')^2}}$."
),
(
r"dgeo::hw::6",
r"沿曲线正交标架 $\{e_1,e_2,e_3=n\}$ 矩阵: 证明 $\lambda_1=k_g$, $\lambda_2=k_n$; 测地挠率 $\tau_g=\lambda_3=(\boldsymbol{n},\dot{\boldsymbol{n}},\dot{\boldsymbol{r}})$?",
r"$\boldsymbol{e}_1=\dot{\boldsymbol{r}}=\boldsymbol{t}$, $\boldsymbol{e}_3=\boldsymbol{n}$; 二阶分解 $\dot{\boldsymbol{t}}=k_g(\boldsymbol{n}\times\boldsymbol{t})+k_n\boldsymbol{n}$, 而 $\boldsymbol{e}_2=\boldsymbol{n}\times\boldsymbol{e}_1$, 故 $\dot{\boldsymbol{e}}_1=k_g\boldsymbol{e}_2+k_n\boldsymbol{e}_3$, 与第一行 $\lambda_1\boldsymbol{e}_2+\lambda_2\boldsymbol{e}_3$ 比较得 $\lambda_1=k_g$, $\lambda_2=k_n$.<br><br>"
r"第二行 $\dot{\boldsymbol{e}}_2=-\lambda_1\boldsymbol{e}_1+\lambda_3\boldsymbol{e}_3$, 第三行 $\dot{\boldsymbol{e}}_3=-\lambda_2\boldsymbol{e}_1-\lambda_3\boldsymbol{e}_2$. 三重积 $(\boldsymbol{e}_3,\dot{\boldsymbol{e}}_3,\boldsymbol{e}_1)=\lang\boldsymbol{e}_3\times\dot{\boldsymbol{e}}_3,\boldsymbol{e}_1\rang$, 用右手正交 $\boldsymbol{e}_3\times\boldsymbol{e}_1=\boldsymbol{e}_2$, $\boldsymbol{e}_3\times\boldsymbol{e}_2=-\boldsymbol{e}_1$ 化简得 $=\lambda_3$; 代回 $\boldsymbol{e}_1=\dot{\boldsymbol{r}}$, $\boldsymbol{e}_3=\boldsymbol{n}$ 即 $(\boldsymbol{n},\dot{\boldsymbol{n}},\dot{\boldsymbol{r}})$."
),
(
r"dgeo::hw::6",
r"两单位切向量场 $v,w$ 夹角 $\theta$: 证明 $\lang\frac{D\boldsymbol{w}}{dt},\boldsymbol{n}\wedge\boldsymbol{w}\rang-\lang\frac{D\boldsymbol{v}}{dt},\boldsymbol{n}\wedge\boldsymbol{v}\rang=\frac{d\theta}{dt}$.",
r"令 $\boldsymbol{e}_2=\boldsymbol{n}\times\boldsymbol{v}$, 右手正交; 写 $\boldsymbol{w}=\cos\theta\,\boldsymbol{v}+\sin\theta\,\boldsymbol{e}_2$. 由协变微分 Leibniz 法则, $D\boldsymbol{w}/dt=\theta'(-\sin\theta\,\boldsymbol{v}+\cos\theta\,\boldsymbol{e}_2)+\cos\theta\,D\boldsymbol{v}/dt+\sin\theta\,D\boldsymbol{e}_2/dt$.<br><br>"
r"由 $|\boldsymbol{v}|=1$ 与度量相容性, $\lang D\boldsymbol{v}/dt,\boldsymbol{v}\rang=0$; 记 $\omega=\lang D\boldsymbol{v}/dt,\boldsymbol{e}_2\rang$. 又 $D\boldsymbol{e}_2/dt=\boldsymbol{n}\times D\boldsymbol{v}/dt$. 代入左端展开, 用叉积内积公式化简, $\lang D\boldsymbol{w}/dt,\boldsymbol{n}\times\boldsymbol{w}\rang=\theta'+\omega$; 减去 $\lang D\boldsymbol{v}/dt,\boldsymbol{n}\times\boldsymbol{v}\rang=\omega$, 得 $\theta'=d\theta/dt$."
),
(
r"dgeo::hw::6",
r"旋转面测地线的克莱罗关系: 证明 $f(u)\sin\theta$ 沿测地线为常数.",
r"$g_{11}=A=(f')^2+(g')^2$, $g_{12}=0$, $g_{22}=f^2$. 测地线 $k_g\equiv0$, 正交网测地线方程给 $\theta'=-\frac{f'}{f\sqrt A}\sin\theta$; 又 $\cos\theta=\dot{u}\sqrt A$, $\sin\theta=f\dot{v}$.<br><br>"
r"求导 $\frac{d}{ds}(f\sin\theta)=f'\dot{u}\sin\theta+f\cos\theta\,\theta'=f'\frac{\cos\theta}{\sqrt A}\sin\theta-f\cos\theta\frac{f'}{f\sqrt A}\sin\theta=0$, 故 $f(u)\sin\theta$ 沿 $C$ 常数."
),
(
r"dgeo::hw::6",
r"旋转面 $r=(u\cos{}v,u\sin{}v,f(u))$ 的测地线?",
r"$g_{11}=1+(f')^2=:A$, $g_{12}=0$, $g_{22}=u^2$. 克莱罗关系给 $u\sin\theta\equiv{}h$ 常数; 由 $|\dot c|^2=A\dot{u}^2+u^2\dot{v}^2=1$ 与 $u^2\dot{v}=h$, 得 $A\dot{u}^2=1-h^2/u^2$, 必须 $u\ge|h|$, $\dot{u}=\pm\sqrt{(1-h^2/u^2)/A}$.<br><br>"
r"$h=0$ 时 $\dot{v}=0$, $v\equiv{}v_0$, 是经线. 不妨 $h>0$, 相除得 $\frac{dv}{du}=\pm\frac{h\sqrt A}{u\sqrt{u^2-h^2}}$, 积分 $v=v_0\pm\int_h^u\frac{h\sqrt{1+(f'(\sigma))^2}}{\sigma\sqrt{\sigma^2-h^2}}d\sigma$."
),
(
r"dgeo::hw::8",
r"圆柱面 $x^2+y^2=1$ 的和乐群是什么?",
r"参数化 $r(\theta,u)=(\cos\theta,\sin\theta,u)$, $g_{11}=1$, $g_{12}=0$, $g_{22}=1$, 全为常数, 故 $\Gamma^\epsilon{}_{\alpha\beta}\equiv0$. 平行方程组 $(V^\beta)'+V^\epsilon(u^\alpha)'\Gamma^\beta{}_{\alpha\epsilon}=0$ 化为 $(V^1)'=(V^2)'=0$, 平行场分量 $V^1,V^2$ 都是常数.<br><br>"
r"故每个和乐映射 $\Phi_c$ 都是恒等映射, $\operatorname{Hol}(P)=\{\operatorname{id}\}$, 圆柱面和乐群平凡."
),

# ==================== week10 Gauss-Bonnet / 正则曲面 ====================
(
r"dgeo::hw::6",
r"$\mathrm{I}=du^2+G(u,v)dv^2$, $G(0,v)=1$, $G_u(0,v)=0$, 证明 $G=1-u^2K(0,v)+o(u^2)$.",
r"记 $\phi=\sqrt G$; 正交网 $K=-\phi_{uu}/\phi$, 即 $\phi_{uu}=-K\phi$. 初值 $\phi(0,v)=1$, $\phi_u(0,v)=0$. 固定 $v$ 对 $u$ 用积分余项 Taylor: $\phi=1-\int_0^u(u-t)K(t,v)\phi(t,v)dt$.<br><br>"
r"记 $\epsilon=K\phi-K(0,v)\to0$, 积分拆出 $K(0,v)$ 部分 $\frac{u^2}{2}K(0,v)$, 余项 $o(u^2)$; 故 $\phi=1-\frac{u^2}{2}K(0,v)+o(u^2)$, 平方得 $G=\phi^2=1-u^2K(0,v)+o(u^2)$."
),
(
r"dgeo::hw::6",
r"$K<0$ 单连通曲面上, 从一点出发的两条测地线为什么不在 $D$ 内另一点相交?",
r"反设两测地线 $\gamma_1,\gamma_2$ 从 $P$ 出发, 在 $Q$ 再次相交, 首尾相接成简单闭曲线 $C$ (取重合间隔最小的一段, 至多两段测地线弧拼成). 围成同胚于圆盘的区域 $A$.<br><br>"
r"各段在测地线上 $k_g\equiv0$, 故 $\int_{\partial{}A}k_gds=0$. 对 $A$ 用 Gauss-Bonnet: $\int_AKdA+\sum_i(\pi-\beta_i)=2\pi$, 即 $\int_AKdA=\sum_i\beta_i-(n-2)\pi$; $n=0,1,2$ 三种右端都为正. 但 $A$ 上 $K<0$, 左端 $<0$, 矛盾."
),
(
r"dgeo::hw::6",
r"四边形局部 Gauss-Bonnet: 证明 $\int_AKd\sigma+\int_{\partial{}A}k_gds=\alpha_1+\alpha_2+\alpha_3+\alpha_4-2\pi$.",
r"四边形同胚于圆盘, 外角 $\alpha_i^{\mathrm{ext}}=\pi-\alpha_i$. 对 $n=4$ 用局部 Gauss-Bonnet: $\int_AKd\sigma+\int_{\partial{}A}k_gds+\sum_{i=1}^4(\pi-\alpha_i)=2\pi$. 移项, $4\pi-2\pi=2\pi$, 得 $\int_AKd\sigma+\int_{\partial{}A}k_gds=\sum_i\alpha_i-2\pi$."
),
(
r"dgeo::hw::10",
r"证明圆柱面 $x^2+y^2=1$ 是正则曲面, 写出覆盖它的参数化.",
r"分两片: $\Sigma_1=\{x<1\}$ 用 $r_1(\theta,u)=(\cos\theta,\sin\theta,u)$, $0<\theta<2\pi$; $\Sigma_2=\{x>-1\}$ 用 $r_2(\phi,v)=(\cos\phi,\sin\phi,v)$, $-\pi<\phi<\pi$.<br><br>"
r"两片上切向量叉积长度 $=1>0$, 正则且一一; 每点 $|x|\le1$, 若 $x<1$ 属 $\Sigma_1$, 若 $x=1$ 则 $x>-1$ 属 $\Sigma_2$, 两片覆盖 $S$. 重叠处拼接 $\phi=\theta$ 或 $\theta-2\pi$, 为 $C^\infty$ 映射, 故是光滑正则曲面."
),
(
r"dgeo::hw::10",
r"闭圆盘 $\{z=0,x^2+y^2\le1\}$ 与开圆盘 $\{z=0,x^2+y^2<1\}$ 各是不是正则曲面?",
r"事实: 正则曲面片在每点附近是某坐标平面上的函数图 (逆映射定理, 外积三分量行列式至少一个非零).<br><br>"
r"闭圆盘: 取边界点 $P=(1,0,0)$, 反设正则. 若为 $z=f(x,y)$ 图, 定义域开邻域含 $x^2+y^2>1$ 的点, 矛盾; 若为 $y=g(x,z)$ 或 $x=h(y,z)$ 图, 定义域开邻域含 $z\ne0$ 的点, 与 $S\subset\{z=0\}$ 矛盾. 故闭圆盘不正则.<br><br>"
r"开圆盘: $r(u,v)=(u,v,0)$, $u^2+v^2<1$, $r_u\wedge{}r_v=(0,0,1)\ne0$, 一一且为开集上图, 是正则曲面片."
),
(
r"dgeo::hw::10",
r"双叶锥面 $x^2+y^2-z^2=0$ 为什么不是正则曲面?",
r"顶点 $O=(0,0,0)\in S$, 反设在 $O$ 正则, 则邻近为某坐标平面函数图. 若 $z=f(x,y)$: 取 $(x,y)\ne0$, 两点 $(x,y,\pm\sqrt{x^2+y^2})$ 都在 $S$, 同 $(x,y)$ 对应两个 $z$, 与图矛盾; 若 $y=g(x,z)$: 取 $(0,z)$, $z\ne0$, 两点 $(0,\pm|z|,z)$ 同 $(x,z)$ 不同 $y$; 若 $x=h(y,z)$: 两点 $(\pm|z|,0,z)$ 同 $(y,z)$ 不同 $x$. 三种情形都矛盾, 顶点不正则."
),
(
r"dgeo::hw::10",
r"八字形柱面 ($C$ 为 $xy$ 平面 8 字形, $S=\{(x,y,z):(x,y)\in C\}$) 为什么不是正则曲面?",
r"取 $C$ 自交点 $q$, $P=(q,0)\in S$, 反设在 $P$ 正则. 若为 $z=f(x,y)$ 图, 取邻近 $(x,y)$ 与小 $\epsilon\ne0$, $(x,y,\pm\epsilon)$ 都在 $S$, 矛盾. 若为 $y=g(x,z)$ 图: $C$ 在 $q$ 附近由两条不同切向的光滑弧组成, 竖直弧自身在 $q$ 两侧取同一 $x$ 的两点, 或两弧分别 $y=\phi_1(x),\phi_2(x)$ 且 $\phi_1'\ne\phi_2'$, 同一 $x$ 给出不同 $y$, 故 $C$ 不是 $x$ 单值图, 矛盾. $x=h(y,z)$ 图对称互换 $x,y$ 同理矛盾. 故不正则."
),

# ==================== week11 整体性质 ====================
(
r"dgeo::hw::10",
r"证明 $\mathbb{R}^3$ 中不存在紧致极小正则曲面.",
r"极小曲面 $H\equiv0$. 反设存在紧致极小曲面 $S$. 紧致曲面必有一点 $P_0$ 使 $K(P_0)>0$. 另一方面在 $P_0$ 处 $H=(k_1+k_2)/2=0$, 故 $k_2=-k_1$, 于是 $K=k_1k_2=-k_1^2\le0$, 与 $K(P_0)>0$ 矛盾."
),
(
r"dgeo::hw::10",
r"紧致无边曲面 $S$ 上, $d(q)=\frac12|q-p_0|^2$ 的最大值点 $q_0$ 为什么是椭圆点?",
r"最大值点处 $q_0-p_0$ 与 $T_{q_0}S$ 正交, 写 $q_0-p_0=\lambda{}n(q_0)$, $\lambda\ne0$. 取弧长曲线 $\gamma$, 二阶导 $f''(0)=\lang\ddot\gamma(0),q_0-p_0\rang+1=\lambda{}k_n(v)+1\le0$, 故 $\lambda{}k_n(v)\le-1$ 对每个单位切向成立.<br><br>"
r"取两主方向, 法曲率即主曲率 $k_1,k_2$, 得 $\lambda{}k_1\le-1$, $\lambda{}k_2\le-1$; 二者与 $\lambda$ 反号故互同号, $|k_\alpha|\ge1/|\lambda|$, 从而 $K=k_1k_2\ge1/\lambda^2>0$, 是椭圆点."
),
(
r"dgeo::hw::10",
r"紧致连通全脐正则曲面为什么一定是圆球面?",
r"全脐即 $k_1=k_2=k$, $K=k^2\ge0$. 每片邻域由全脐定理是平面或球面一部分; 绝妙定理保证 $K$ 连续, 连通 $S$ 上 $K$ 为同一常数 $c^2$, 故所有片或是平面片, 或是半径 $1/c$ 的球面片. 相邻两片交非空开集, 含该开子集的两个平面或两个等半径球面必重合; 沿连通性逐片传递, 全部落在同一张平面或同一个球面上.<br><br>"
r"$S$ 既是该平面或球面的开子集又是紧致闭子集; 平面无界而 $S$ 有界, 不可能等于平面, 故 $S$ 等于球面, 即半径 $1/c$ 的圆球面."
),
(
r"dgeo::hw::10",
r"紧致连通可定向, 非球面的曲面上, 为什么存在 $K>0$, $K=0$, $K<0$ 的点?",
r"非球面则亏格 $g\ge1$, $\chi=2(1-g)\le0$. 紧致曲面存在 $K>0$ 点.<br><br>"
r"$K=0$: 反设 $K$ 处处非零, $K$ 连续且 $S$ 连通故不变号; 已有一点 $K>0$, 则 $K>0$ 处处, $\int_SKdA>0$, 但 Gauss-Bonnet 给 $\int_SKdA=2\pi\chi\le0$, 矛盾.<br><br>"
r"$K<0$: 反设 $K\ge0$ 处处. 若 $\chi<0$, 积分 $2\pi\chi<0$ 与 $K\ge0$ 矛盾; 若 $\chi=0$, 积分 $=0$, $K$ 连续非负故 $K\equiv0$, 又与存在 $K>0$ 点矛盾."
),
(
r"dgeo::hw::10",
r"$K>0$ 且无脐点的曲面, 为什么不存在一点使 $H$ 取最大同时 $K$ 取最小?",
r"反设存在这样的 $p$; $K>0$ 主曲率同号, $H>0$ 故同为正, 约定 $k_1<k_2$. $H$ 最大, $K$ 最小给 $dK=0$, $dH=0$, 即 $k_2dk_1+k_1dk_2=0$, $(dk_1+dk_2)/2=0$; 代入得 $(k_2-k_1)dk_1=0$, 因 $k_2\ne k_1$, 故 $\nabla k_1=\nabla k_2=0$.<br><br>"
r"曲率线网下 Codazzi 两式给 $(\partial_2k_1)E=\frac{k_2-k_1}{2}\partial_2E$, $(\partial_1k_2)G=\frac{k_1-k_2}{2}\partial_1G$; 梯度零在 $p$ 处给 $\partial_2E=\partial_1G=0$, 重参数化使 $p$ 处 $g=\delta$. 再求导并代入正交网 $K$ 公式, 得 Hessian 关系 $B_{11}=A_{22}+(k_2-k_1)K$.<br><br>"
r"$H$ 最大给 $H$ 的 Hessian 半负定, $K$ 最小给 $K$ 的 Hessian 半正定; 写成 $S=A+B\preceq0$, $T=k_2A+k_1B\succeq0$, 化简 $T=HS-D_0D$, 推出左端 $S_{11}+D_{11}\le0$, 右端 $S_{22}-D_{22}+2(k_2-k_1)K>0$, 与关系等式矛盾."
),
]
