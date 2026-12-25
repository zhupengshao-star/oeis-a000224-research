# OEIS A000224 与 Ordowski 同余

[研究台题面](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a000224-problem) · [OEIS A000224](https://oeis.org/A000224) · [社区讨论 #12824](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/12824) · [后续研究与复核](https://github.com/zhupengshao-star/oeis-a000224-research/pulls)

**整题仍未解决。** 这里公开必要条件、限定范围的计算证书和方法的适用边界。未提交整题证明，未获官方 accept。

Partial results on Ordowski’s congruence. The Python checks cover the stated finite region only. The general composite case remains open.

令 $A(n)$ 为模 $n$ 的平方像个数，包含零，每个剩余类只计一次。猜想断言对所有 $n>1$，

$$
A(n)(A(n)-1)\mid n^2-1 \quad\Longleftrightarrow\quad n\text{ 为奇素数}.
$$

奇素数 $p$ 给出 $A(p)=(p+1)/2$，相应商为 4。偶数 $n$ 的 $n^2-1$ 是奇数，而 $A(n)(A(n)-1)$ 是偶数。下面研究奇合数，记 $F=A(n)$，$r=\omega(n)$ 为不同素因子个数，若同余成立则记 $K=(n^2-1)/(F(F-1))$。

## 可以直接使用的结果

| 研究问题 | 得到的限制 | 范围 |
|---|---|---|
| [一个素幂块能有多大](notes/blocks.md) | 若 $p\parallel n$，则 $p^7<(6n)^4$。若 $p^2\parallel n$，则 $(p^2)^7<(14n)^4$ | 对其余素因子的次数不作限制 |
| [靠近平方数时如何限制分侧](notes/norm.md) | $K=M^2-h$，$1\le h\le M$ 且 $h\mid 2M$ 时，$Ky^2-x^2$ 的最小正整数值是 $2M-1-h$ | 范数引理适用于整数 $M\ge2$。应用到分侧有额外条件 |
| [哪些商和高度已经排除](notes/window.md) | $7\le r\le31$，$1\le h=4^r-K\le r$，$Fh^r\le(4r4^r)^r$ 的交集中没有解 | 只对奇平方自由合数。没有假定 $(p_i+1)/2$ 互素，也没有要求整项分侧 |
| [有限域检验能看出什么](notes/witness.md) | 对奇平方自由 $n$ 和任意候选 $F$，存在反驳见证当且仅当 $\operatorname{lcm}_i((p_i+1)/2)\nmid F$ | 检验单独不能确定真实乘积。另给非平方自由数时检验本身的等价式 |

第三行有一个不需要预先算商的推论。若 $7\le r\le31$，各素因子只出现一次，且 $p_{\max}\le4p_{\min}$，则反例必须满足

$$
p_{\min}<\frac{2r4^r}{r+1}-1.
$$

这条上界随 $r$ 指数增长，无法排除 $p_i$ 在 $r(\log r)^3$ 附近的均衡情形。若各 $(p_i+1)/2$ 两两互素，最小公倍数与乘积之间没有重数损失，仍需利用完整方程排除真实乘积本身。单靠增大见证搜索范围无法填上这一步。

## 怎样复算

在仓库根目录运行。只需 Python 3.10 或更高版本的标准库，请保留断言。

~~~sh
python -B -S checks/all36.py
python -B -S checks/checkall36.py
python -B -S checks/witness36.py
~~~

- 主程序核对整数分解表，生成 475 组参数下的 29,718 个模根类。高度、方程和奇偶条件留下 332 个点。224 个有过小因子，108 个有有限域见证，未决 0 个。
- 复核程序重新检查所有证书和模根数目，并对其中 115 组参数另用单位作用重建全部 316 个点。两套穷尽方法的重叠只在这 115 组。
- 第三个程序对 12,300 对小参数逐个核对见证的等价条件。一般情形的论证见正文。

[原始输出](checks/output.txt) · [逐点证书](checks/certs36.json) · [分解数据](checks/factors36.json)

## 来源与验证层次

题目由 Thomas Ordowski 在 [OEIS](https://oeis.org/A000224) 提出。正式声明可对照 [The Formal Conjectures Authors 的 OEIS/224](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/OEIS/224.lean)。相关部分结果见 [Markus Pattung 的项目](https://github.com/shaivsaga/oeis-a224-partial-lean) 及 [zhangyuetong 的素因子估计](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/12824#discussioncomment-20561030)。计算使用中国剩余定理、简单连分数的 Legendre 判据和有限域 Frobenius 等式。

研究及复验使用了 Codex 辅助。负范数下界和给定分侧后的整数不等式另经本地 Lean 4.36 检查。此处仅发布数学笔记和计算材料，有限区间核验使用 Python，未把这些材料作为已核验的社区 Lean 模块。
