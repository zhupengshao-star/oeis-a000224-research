# 用一个已知约数检验均衡输入

这页处理 [有限商区间](../notes/window.md) 没有涉及的一类商。在素因子处于同一倍长区间时，即使种数很大，也能只凭 $K-4$ 的一个合适约数和一个符号，用有理数逼近检验该商。**限制在于需要足够大的约数以及模该约数的根。** 第三节只排除三个具体的商，未排除该种数的其他商。

## 1. 缩窄计数高度

设 $n=\prod p_i$ 是奇平方自由合数，$r\ge7$，$p_{\max}\le2p_{\min}$。记 $q_i=(p_i+1)/2$，$F=\prod q_i$，$M=2^r$，$R=M^2$。若 $n^2-1=KF(F-1)$，令 $h=R-K$。取

$$
100\le h\le R/100.
$$

记 $T=\sum 1/q_i$。由[倒数和估计](../notes/window.md)有 $h/R<T<(2h+1)/(2K-1)$。若 $P=\min q_i,\ Q=\max q_i$，则 $Q\le2P$。逐项用 $q_i+PQ/q_i\le P+Q$，取平均再用算术几何平均不等式，得到

$$
\left(\frac{\sum q_i}{r}\right)\frac{T}{r}\le\frac{(P+Q)^2}{4PQ}\le\frac98.
$$

所以

$$
L=\left(\frac{r(2K-1)}{2h+1}\right)^r<F\le
U=\left(\frac{9rR}{8h}\right)^r.
$$

有 $(U/L)^{1/r}\le(9/8)(2.01)/(1.98-1/16384)<23/20$。定义 $Y_0=2\lfloor L\rfloor+1$ 和 $Y=2\lfloor U\rfloor-1$。真点满足 $Y_0\le y=2F-1\le Y$，且 $Y/Y_0<2(23/20)^r$。

## 2. 每个根至多给出一个候选

置 $x=2n,\ D=K-4$，则 $Ky^2-x^2=D$。只需给定一个约数 $d\mid D$ 和整数 $s$，使

$$
d>8(23/10)^r,\qquad x\equiv sy\pmod d.
$$

并非所有解都预先具有同一个 $s$。例如当 $d$ 是大于 $\sqrt D$ 的奇素数时，$d\nmid y$，因为否则 $d\mid x$ 且 $d^2\mid D$。于是只要试 $s=\pm2$。在一般复合模数下不能作这个简化。

令 $z=(x-sy)/d$ 及 $\alpha=(\sqrt K-s)/d$。由范数等式，

$$
0<\alpha-\frac zy=\frac{D}{d y(\sqrt K y+x)}
  <\frac{M}{d y^2}<\frac1{4Yy}.
$$

最后一步用 $4MY/y<8(23/10)^r$。取 $H=8Y^2$，$c=\lfloor H\alpha\rfloor/H$。则 $|c-z/y|<3/(8Yy)$。分母不超过 $Y$ 的任意其他有理数与 $z/y$ 相距至少 $1/(Yy)$，所以 $z/y$ 是离 $c$ 唯一最近的这种分数。

即便 $z,y$ 有公因数也能还原。写最近分数为既约 $u/v$，$v>0$，置 $a=du+sv$。必须有正整数 $g$ 满足

$$
(x,y)=(ga,gv),\qquad g^2(Kv^2-a^2)=D.
$$

由此检验正性、整平方、奇偶和高度。若留下整数点，还须检验真实平方像计数。[balanced.py](balanced.py) 只用整数平方根和精确分数。该检验不需要其他可能反例，不依靠渐近常数。

## 3. 一个可以逐个核算的例子

取 $r=3134,\ P_0=1634923$。要求 $P_0\le p_i\le2P_0$ 且所有 $p_i,q_i$ 均为素数。区间里有 5,228 对。附加

$$
3^{3948}\mid K-4.
$$

因为每个 $q_i>3$ 且 $2q_i-1$ 为素数，故 $q_i\equiv p_i\equiv1\bmod3$。于是 $x\equiv2,\ y\equiv1\bmod3$，$3\nmid x+2y$。由

$$
(x-2y)(x+2y)=(K-4)(y^2-1)
$$

知 $d=3^{3948}$ 满足 $d\mid x-2y$，只取 $s=2$ 即可。

由 $r/P_0\le T\le2r/(P_0+1)$ 及第一节的严格估计可得

$$
\frac{2rR-r-P_0}{2(P_0+r)}<h<\frac{2rR}{P_0+1}.
$$

这些界蕴含 $100\le h\le R/100$，且 $K=4+td$ 只允许 $t=1513,1514,1515$。三个最近分数均未通过范数检验。

**独立证书。** 每个 $t$ 在 [farey.json](farey.json) 中对应四个十六进制整数 $u,v,w,z$。它们给出

$$
\frac uv+\frac{M}{dY_0^2}<\frac{\sqrt K-2}{d}<\frac wz,\qquad
wv-uz=1,\quad 0<v,z\le Y,\quad v+z>Y.
$$

[farey.py](farey.py) 用整数平方比较两个严格不等式。任意严格位于这对邻分数之间的分数 $a/b$，$b>0$，都满足 $b=z(av-bu)+v(bw-az)\ge v+z>Y$。而第 2 节要求的分数必落在这个开区间，故不可能存在。这个核验无需信任最近分数算法。

在仓库根目录下运行以下两项，使用 Python 3.10 或更新版本，保留断言。

~~~sh
python -B -S balanced/farey.py
python -B -S balanced/balanced.py
~~~

第一项直接核对三对邻分数，第二项独立筛出素数对并重算最近分数。可选的重建命令为 `python -B -S balanced/farey.py --make`，会重新写入证书文件。两种方法的[输出](output.txt)均随附。

上述倍长条件和商差区间允许 $p_i$ 在 $r(\log r)^3$ 的量级。例中最大的额外限制是 $3^{3948}\mid K-4$。这个条件并非从原题推出，也没有证据表明所有候选商都有能指定符号的足够大的约数。
