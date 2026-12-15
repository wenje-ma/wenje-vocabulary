# -*- coding: utf-8 -*-
"""2026-12-15 审计合并: 把 J/Y 组可硬算条目追加到现有 14 张卡.
每条五元组: (nid, 正面追加, 背面追加, 背面旧句替换前, 替换后); 替换项没有则 None.
"""

# nid 1796736848235 dgeo::1 正则曲线/弧长公式 — Y7 上确界弧长, 直线最短
A = (
1796736848235,
r"""<br><br>- 若把弧长定义为折线长的上确界 $L=\sup_PL(P)$, 光滑曲线上等于什么?<br><br>- 上界与下界各怎么夹?<br><br>- 为什么 $E^3$ 中两点之间直线最短?""",
r"""<br><br>- 等于 $\int_a^b|\alpha'|dt$, 两种定义在光滑曲线上给同一个数.<br><br>- 上界: 对划分 $P$, $\alpha(t_i)-\alpha(t_{i-1})=\int\alpha'dt$, 取模用三角不等式 $|\alpha(t_i)-\alpha(t_{i-1})|\le\int|\alpha'|dt$, 逐段求和再取上确界.<br><br>- 下界: $\alpha'$ 一致连续, 每段 $|\alpha(t_i)-\alpha(t_{i-1})|\ge|\alpha'(t_{i-1})|\Delta{}t_i-\varepsilon\Delta{}t_i$; 求和令步长趋于零, 由 $\varepsilon$ 任意即得.<br><br>- 直线最短: 取单位方向 $u=(Q-P)/|Q-P|$, $|\alpha'|\ge\lang\alpha',u\rang=(\lang\alpha,u\rang)'$, 积分得 $L\ge|Q-P|$, 等号当且仅当 $\alpha'$ 恒与 $u$ 同向.""",
None, None,
)

# nid 1796736848270 dgeo::1 法平面定点/球面曲线/全挠率 — Y13 切线, 主法线过定点
B = (
1796736848270,
r"""<br><br>- 切线过定点是什么曲线? 主法线过定点呢?""",
r"""<br><br>- 切线过原点即 $r=\lambda{}t$, 求导代入 $\dot t=\kappa{}n$, 比较系数得 $\lambda'=1$, $\lambda\kappa=0$, 故 $\kappa\equiv0$, 是直线.<br><br>- 主法线过原点即 $r=\mu{}n$, 求导代入 $\dot n=-\kappa{}t+\tau{}b$, 比较系数得 $\mu'=0$, $\mu\kappa=-1$, $\mu\tau=0$, 故 $\mu$ 为常数, $\kappa=-1/\mu$, $\tau\equiv0$, 是半径 $|\mu|$ 的圆.<br><br>- 与法平面过定点区分: 法平面条件是 $\lang{}r-P_0,t\rang=0$, 结论落在球面上; 切线, 主法线条件分别是 $r\parallel{}t$, $r\parallel{}n$.""",
None, None,
)

# nid 1796736848249 dgeo::1 Frenet/刚体运动 — Y12 反向等距
# 旧第三条 "曲率变号" 口径不精确, 原地替换为 $\kappa$ 不变, $\tau$ 反号
C_OLD = r"""- $\det{}A=1$ 曲率不变, 保向等距变换; $\det{}A=-1$ 曲率变号, 反向等距变换."""
C_NEW = r"""- $\det{}A=1$ 保向等距变换, 弧长, $\kappa,\tau$ 不变; $\det{}A=-1$ 反向等距变换, 弧长与 $\kappa$ 不变, 混合积带行列式符号, $\tilde\tau=-\tau$."""
C = (
1796736848249,
r"""<br><br>- 反向等距 $\det{}T=-1$ 下 $\kappa,\tau$ 各怎么变?""",
"",
C_OLD, C_NEW,
)

# nid 1796736848255 dgeo::1 Frenet 定义/方程/一般参数 — Y6 Darboux 旋转向量
D = (
1796736848255,
r"""<br><br>- Darboux 旋转向量是什么?""",
r"""<br><br>- $v=\tau{}t+\kappa{}b$, 使 $\dot t=v\wedge{}t$, $\dot n=v\wedge{}n$, $\dot b=v\wedge{}b$; 分量由 Frenet 方程比较系数得出.""",
None, None,
)

# nid 1796736848261 dgeo::1 κτ 常数三类/切线像 — Y5 一般螺旋线
E = (
1796736848261,
r"""<br><br>- $\tau=c\kappa$ 的一般螺旋线等价判据是什么?""",
r"""<br><br>- $\tau=c\kappa$ 等价于存在常向量 $v=ct+b$, 即切线与定方向成定角; 令 $v=ct+b$ 求导, $\dot v=c\kappa{}n-\tau{}n=0$, 与 $\tau/\kappa=c$ 一致.""",
None, None,
)

# nid 1796736848347 dgeo::7 等温存在/球极投影 — Y14 等温 K 闭式
F = (
1796736848347,
r"""<br><br>- 等温度量 $I=\rho^2(du^2+dv^2)$ 的 $K$ 闭式是什么?""",
r"""<br><br>- $K=-\Delta\ln\rho/\rho^2$, 即 Liouville 方程 $\Delta\Psi=-\lambda^2e^{2\Psi}$, $\Psi=\ln\rho$.""",
None, None,
)

# nid 1796736848275 dgeo::2 正则参数曲面/单位法向 — J4 局部图引理
G = (
1796736848275,
r"""<br><br>- 正则曲面片为什么局部必是某坐标平面上的函数图?""",
r"""<br><br>- $r_u\wedge{}r_v\ne0$ 时三个 Jacobi 行列式至少一个非零, 由逆映射定理可反解出 $z=f(x,y)$, 或 $y=g(x,z)$, 或 $x=h(y,z)$ 之一; 正则性失效常出现在锥顶, 自交线与参数退化处.""",
None, None,
)

# nid 1796736848278 dgeo::2 I 与面积元 — J1a 图形式 I/W, J5 隐式化图
H = (
1796736848278,
r"""<br><br>- 图 $z=f(x,y)$ 的第一基本形式系数与面积系数 $W$ 怎么写?<br><br>- 隐式曲面 $F(x,y,z)=0$ 上 $F_z\ne0$ 时, 怎么化回函数图?""",
r"""<br><br>- 图 $r(x,y)=(x,y,f(x,y))$: $r_x=(1,0,f_x)$, $r_y=(0,1,f_y)$; $g_{11}=1+f_x^2$, $g_{12}=f_xf_y$, $g_{22}=1+f_y^2$, $W=\sqrt{1+f_x^2+f_y^2}$.<br><br>- 隐式曲面: $F_z\ne0$ 时局部解出 $z=z(x,y)$, 隐函数定理给 $z_x=-F_x/F_z$, $z_y=-F_y/F_z$, 再按图形式算 $g,b$.""",
None, None,
)

# nid 1796736848281 dgeo::2 II 两种写法 — J1b 图形式 II 系数
I = (
1796736848281,
r"""<br><br>- 图 $z=f(x,y)$ 的第二基本形式系数怎么写?""",
r"""<br><br>- $b_{11}=f_{xx}/W$, $b_{12}=f_{xy}/W$, $b_{22}=f_{yy}/W$, $W=\sqrt{1+f_x^2+f_y^2}$; 法向取 $n=(-f_x,-f_y,1)/W$.""",
None, None,
)

# nid 1796736848290 dgeo::3 对角化/曲率线 — J2 补全 II=k1E du²+k2G dv²
J = (
1796736848290,
"",
r"""<br><br>- 曲率线网下 $b_{11}=k_1g_{11}$, $b_{22}=k_2g_{22}$, 即 $II=k_1Edu^2+k_2Gdv^2$.""",
None, None,
)

# nid 1796736848287 dgeo::3 H/K/W/Euler — J1c 图形式 K/H, Y3 平行曲面, Y8 面积比
K = (
1796736848287,
r"""<br><br>- 图形式的 $K,H$ 闭式是什么?<br><br>- 平行曲面 $S_\lambda=r+\lambda n$ 的 $I_\lambda,b_\lambda,H_\lambda,K_\lambda$ 怎么算?<br><br>- Gauss 映射的面积伸缩率与 $K$ 是什么关系?""",
r"""<br><br>- 图形式: $K=(f_{xx}f_{yy}-f_{xy}^2)/W^4$, $H=((1+f_y^2)f_{xx}-2f_xf_yf_{xy}+(1+f_x^2)f_{yy})/(2W^3)$.<br><br>- 平行曲面: 取主方向基, $r_{\lambda,\alpha}=(1-\lambda k_\alpha)r_\alpha$; $K_\lambda=K/(1-2\lambda H+\lambda^2K)$, $H_\lambda=(H-\lambda K)/(1-2\lambda H+\lambda^2K)$, 切平面与原曲面平行.<br><br>- Gauss 映射: $n_1\wedge{}n_2=K r_1\wedge{}r_2$, 局部面积比的极限就是 $K$; $K\ne0$ 时 Gauss 映射由反函数定理局部正则.""",
None, None,
)

# nid 1796736848296 dgeo::4 Gauss-Codazzi — J3 曲率线网化简 + 主曲率导数式
L = (
1796736848296,
r"""<br><br>- 正交曲率线网下 Codazzi 方程化简成什么? 主曲率导数式是什么?""",
r"""<br><br>- 曲率线网 $g_{12}=b_{12}=0$, $b_{\alpha\alpha}=k_\alpha g_{\alpha\alpha}$; Codazzi 对角分量化为 $\partial_2b_{11}=H\partial_2g_{11}$, $\partial_1b_{22}=H\partial_1g_{22}$.<br><br>- 代回 $b_{11}=k_1g_{11}$ 得 $\partial_2k_1=\frac{k_2-k_1}{2}\frac{\partial_2g_{11}}{g_{11}}$, 同理 $\partial_1k_2=\frac{k_1-k_2}{2}\frac{\partial_1g_{22}}{g_{22}}$.""",
None, None,
)

# nid 1796736848334 dgeo::6 旋转面曲率线/经线测地 — Y4 Clairaut
M = (
1796736848334,
r"""<br><br>- 旋转面测地线的 Clairaut 关系是什么?""",
r"""<br><br>- 旋转面 $g_{11}=A(u)$, $g_{22}=f(u)^2$, 测地线方程沿 $\theta$ 方向给守恒量 $f(u)\sin\theta=\text{const}$, 等价于 $u^2\dot v$ 守恒; $\theta$ 为切方向与经线的夹角.""",
None, None,
)

# nid 1796736848313 dgeo::5 直纹面/可展 — Y2 正螺面与直纹极小, Y11 常系数平面柱面
N = (
1796736848313,
r"""<br><br>- 正螺面 $r=(u\cos{}v,u\sin{}v,bv)$ 的 $g,b$ 是多少, 为什么是极小曲面?<br><br>- 直纹极小曲面只有哪两种?<br><br>- $I,II$ 系数全为常数的曲面是哪两种?""",
r"""<br><br>- 正螺面: $r_u=(\cos{}v,\sin{}v,0)$, $r_v=(-u\sin{}v,u\cos{}v,b)$, $g_{11}=1$, $g_{12}=0$, $g_{22}=u^2+b^2$; $n=(b\sin{}v,-b\cos{}v,u)/\sqrt{b^2+u^2}$, $b_{11}=b_{22}=0$, $b_{12}=-b/\sqrt{b^2+u^2}$; $H=0$, 是极小曲面.<br><br>- 直纹极小只有平面与正螺面: $H=0$ 逼出 $\lang{}c',l\rang=0$ 且 $\lang{}c',l'\rang=0$; $l'\ne0$ 时 $l$ 绕定方向匀速转动, 是正螺面, $l'\equiv0$ 时母线方向不变且 $c$ 为直线, 是平面.<br><br>- 系数全常数: $\Gamma=0$, 由 Gauss 方程得 $\det{}b=0$, $K=0$; $b\equiv0$ 为平面, $\operatorname{rank}B=1$ 时常特征向量方向 $r_1$ 为常向量, 得圆柱面, 准线是圆.""",
None, None,
)

CARDS = [A, B, C, D, E, F, G, H, I, J, K, L, M, N]
