# -*- coding: utf-8 -*-
# 2026-12-15 审计后真独立知识点: 常 H/常 K 常 H 分类一张保留为新卡.
# 测地挠率两张(第三系数定义, $\tau=\tau_g+\dot\psi$ 与球面闭曲线 $\tau=0$ 点)
# 同日用户判定为拓展内容, 无需掌握, 已暂停(queue=-1, 可逆); 留作素材, 重建脚本不召回.
# 顺序按章: ch5 在前, ch6 在后; 新卡位置也按这个顺序排.
CARDS_ACTIVE = [
("dgeo::5",
r"""- $K$ 与 $H$ 都是常数时, 主曲率怎么样? 局部只有哪几种曲面?<br><br>- $H$ 为常数时, 非全脐曲面在非脐点邻域能取到什么参数形式?<br><br>- 全脐与非全脐两条支路各怎么走到底?""",
r"""- $k_{1,2}=H\pm\sqrt{H^2-K}$ 是特征方程 $\lambda^2-2H\lambda+K=0$ 的两根, $K,H$ 都为常数故 $k_1,k_2$ 都是常数; 局部只有平面, 球面, 圆柱面的一部分.<br><br>- 全脐一支: $k_1=k_2=k$ 为常数, $k=0$ 时 $II=0$, 局部是平面; $k\ne0$ 时由 $\partial_\alpha(n+kr)=0$ 得 $n+kr$ 为常向量, 曲面落在半径 $1/|k|$ 的球面上.<br><br>- 非全脐一支: 取曲率线网, 由化简的 Codazzi 方程 $\partial_2b_{11}=H\partial_2g_{11}$ 与 $b_{11}=k_1g_{11}$ 得 $(k_1-H)\partial_2g_{11}=0$; $k_1\ne{}k_2$ 时 $k_1-H=(k_1-k_2)/2\ne0$, 故 $\partial_2g_{11}=0$, 同理 $\partial_1g_{22}=0$, 于是 $g_{11}=g_{11}(u)$, $g_{22}=g_{22}(v)$.<br><br>- 把两个系数各自归一, 正交网曲率公式里 $g_{22}$ 不含 $u$, 得 $K=0$; 一个主曲率为零, 另一个为常数 $k\ne0$, 由曲面基本定理这一支是半径 $1/|k|$ 的圆柱面.<br><br>- 常 $H$ 的非全脐一支: 在非脐点邻域取等温参数, $I=\lambda(du^2+dv^2)$, $II=(1+\lambda H)du^2-(1-\lambda H)dv^2$, 其中 $\lambda=1/\varepsilon$, $\varepsilon=(k_1-k_2)/2$; 这一支 $K$ 不必为零, 不是柱面.<br><br>- 核对: $K&lt;0$ 与两个主曲率都为常数不相容, 鞍形曲面不会出现在常 $K$ 常 $H$ 的分类里."""),
]

SUSPENDED_CARDS = [
("dgeo::6",
r"""- 沿曲面上曲线取正交标架 $\{e_1=t,e_2=n\wedge{}t,e_3=n\}$, 运动方程三个系数各是什么?<br><br>- 为什么 $\lambda_1=k_g$, $\lambda_2=k_n$?<br><br>- 测地挠率怎么定义, 怎么写成混合积?""",
r"""- 运动方程: $\dot e_1=\lambda_1e_2+\lambda_2e_3$, $\dot e_2=-\lambda_1e_1+\lambda_3e_3$, $\dot e_3=-\lambda_2e_1-\lambda_3e_2$; 系数矩阵反对称, 由 $\lang{}e_i,e_j\rang=\delta_{ij}$ 求导得 $\lang\dot e_i,e_j\rang+\lang{}e_i,\dot e_j\rang=0$.<br><br>- $\lambda_1=\lang\dot e_1,e_2\rang$, $\lambda_2=\lang\dot e_1,e_3\rang$; $\dot e_1=\ddot r$ 在切平面内垂直于切向的投影是 $k_g$, 法向投影是 $k_n$, 故 $\lambda_1=k_g$, $\lambda_2=k_n$, 与 $\ddot r=k_g(n\wedge{}t)+k_nn$ 一致.<br><br>- $\tau_g=\lambda_3=\lang\dot e_3,e_2\rang$ 称为测地挠率; 由第三行 $\dot e_3=-\lambda_2e_1-\lambda_3e_2$ 算混合积 $(e_3,\dot e_3,e_1)=\lambda_3$, 又 $e_3=n$, $e_1=\dot r$, 故 $\tau_g=(n,\dot n,\dot r)$.<br><br>- 读法: $\tau_g$ 量法向沿曲线绕切向扭转的速率, 与 $k_g$ 相互独立; 球面纬线上 $k_g\ne0$ 而 $\tau_g=0$."""),

("dgeo::6",
r"""- 空间曲线挠率 $\tau$ 与测地挠率 $\tau_g$ 差什么?<br><br>- 球面曲线的 $\tau_g$ 是多少, 为什么?<br><br>- 单位球面上的光滑闭曲线为什么必有 $\tau=0$ 的点?""",
r"""- $\tau=\tau_g+\dot\psi$, 其中 $\psi$ 是 Frenet 副法向 $b$ 与曲面单位法向 $n$ 的夹角; 两个标架共用切向 $e_1=t$, 挠率只差绕 $e_1$ 的相对转动速率.<br><br>- 球面: 取单位法向 $n=\pm(r-r_0)/R$, 则 $\dot n=\pm\dot r/R$, 三个向量里两个共线, $(n,\dot n,\dot r)=0$, 即 $\tau_g\equiv0$, 于是球面曲线上 $\tau=\dot\psi$.<br><br>- 闭曲线沿一周积分得 $\oint\tau{}ds=\Delta\psi$; $b$ 与 $n$ 都回到原值, 夹角增量为 $2k\pi$, 故 $\oint\tau{}ds=0$.<br><br>- 若 $\tau$ 处处不为零, 由连续性 $\tau$ 恒正或恒负, 积分不可能为零, 矛盾; 故必存在 $\tau=0$ 的点.<br><br>- 对照: 同一事实在全挠率写法里是 $\oint(\tau/\kappa)ds=0$, 因为 $\tau/\kappa=\lang{}r,b\rang'$, 闭曲线上全导数积分为零."""),
]

CARDS = CARDS_ACTIVE
