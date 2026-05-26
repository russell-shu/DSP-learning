# 第2章：时域中的离散时间信号和系统

> 本章核心思想：**在 LTI 假设下，离散时间信号与系统本质上等价——系统由其冲激响应唯一确定。**  
> 因此后续章节只需关注序列的时域与频域性质，信号与系统统一处理。

---

## 2.1 离散时间信号

### 2.1.1 信号的时域表示

离散时间信号由连续信号等间隔采样得到：

$$x[n] = x_a(nT_s), \quad T_s \text{ 为采样间隔}$$

**三种表示方式：**

1. **序列表示**（带原点标注）：
   $$\{x[n]\} = \{\ldots, 0.95, -0.2, \underline{2.17}, 1.1, 0.2, \ldots\}$$

2. **向量表示**（有限长）：
   $$\mathbf{x} = [x[0], x[1], \ldots, x[N-1]]^T \in \mathbb{R}^N$$

3. **显式表达式**：
   $$x[n] = \sin(0.5\pi n), \quad y[n] = \exp(-0.5n)$$

**单位抽样表示（δ[n] 分解）**：任意序列可表示为 δ[n] 的加权移位之和：

$$x[n] = \sum_{k=-\infty}^{\infty} x[k]\,\delta[n-k]$$

其中单位抽样序列定义为：

$$\delta[n] = \begin{cases} 1, & n = 0 \\ 0, & n \neq 0 \end{cases}$$

---

### 2.1.2 六种基本序列

#### ① 单位抽样序列 δ[n]

![单位抽样序列](../images/ch02_unit_sample.png)

**Python 生成**：
```python
n = np.arange(-10, 21)
delta = np.where(n == 0, 1, 0)
```

δ[n] 是 DSP 中**最重要的基本信号**——任何序列都可通过 δ[n] 的线性组合表示。

#### ② 单位阶跃序列 μ[n]

![单位阶跃序列](../images/ch02_unit_step.png)

$$\mu[n] = \begin{cases} 1, & n \geq 0 \\ 0, & n < 0 \end{cases}$$

**阶跃与抽样的关系**：
$$\mu[n] = \sum_{m=0}^{\infty} \delta[n-m] = \sum_{k=-\infty}^{n} \delta[k]$$
$$\delta[n] = \mu[n] - \mu[n-1]$$

> 💡 μ[n] 的一个关键用途是将非因果序列转换为因果序列：$x_{\text{causal}}[n] = x[n] \cdot \mu[n]$

#### ③ 因果指数衰减序列

![指数序列](../images/ch02_exponential.png)

$$x[n] = \alpha^n \mu[n], \quad |\alpha| < 1$$

| α 范围 | 行为 |
|--------|------|
| $0 < \alpha < 1$ | 单调衰减 |
| $-1 < \alpha < 0$ | 振荡衰减 |
| $|\alpha| > 1$ | 发散（不稳定）|
| |α| 为复数 | 衰减+振荡包络 |

**应用**：热传导方程、RC 电路放电过程、AR 模型的基础。

#### ④ 矩形窗序列

![矩形窗](../images/ch02_rect_window.png)

$$w[n] = \begin{cases} 1, & N_1 \leq n \leq N_2 \\ 0, & \text{其他} \end{cases}$$

窗序列长度为 $L = N_2 - N_1 + 1$，用于**截断无限长序列**：
$$x_w[n] = w[n] \cdot x[n]$$

> ⚠️ 截断会引入**频谱泄露**问题（详见第4章）。

#### ⑤ 正弦序列

![正弦序列](../images/ch02_sinusoid.png)

$$x[n] = A\cos(\omega n + \phi), \quad -\infty < n < +\infty$$

其中 $\omega$ 为**归一化角频率**（弧度/样本）：
$$\omega = \Omega_0 T_s = \frac{2\pi\Omega_0}{\Omega_s}$$

**关键性质：**

| 性质 | 说明 |
|------|------|
| **周期性** | 正弦序列周期 ⇔ 存在非零整数 $m,k$ 使 $m\omega = 2k\pi$ |
| **混叠** | $\cos((\omega+2\pi k)n) = \cos(\omega n)$，频率不是唯一的 |
| **低频区** | ω 在 0, 2π, 4π… 附近频率低 |
| **高频区** | ω 在 π, 3π, 5π… 附近频率高 |

![混叠示意图](../images/ch02_aliasing.png)

> 🔴 **重要结论**：离散正弦序列的频率不是单调增加的！基本频率区间为 $[-\pi, \pi]$。

#### ⑥ 复正弦序列

$$x[n] = A\alpha^n, \quad A,\alpha \in \mathbb{C}$$

利用欧拉公式设 $A = |A| e^{j\phi}$，$\alpha = e^{\sigma + j\omega}$：
$$\begin{aligned} x_r[n] &= |A| e^{\sigma n} \cos(\omega n + \phi) \\ x_i[n] &= |A| e^{\sigma n} \sin(\omega n + \phi) \end{aligned}$$

---

### 2.1.3 信号的分类

**按长度**：
```
有限长序列 ──── 非零值在有限区间内
无限长序列 ─┬─ 右边序列 (n < N1 时为零)
             └─ 左边序列 (n > N2 时为零)
```

**按周期性**：
$$x[n] = x[n + kN], \quad k \in \mathbb{Z}$$

**按对称性**（实序列）：任意序列可分解为偶部+奇部

![对称分解](../images/ch02_symmetry.png)

$$\begin{aligned}
x_o[n] &= \frac{1}{2}(x[n] - x[-n]) \quad \text{(奇部)} \\
x_e[n] &= \frac{1}{2}(x[n] + x[-n]) \quad \text{(偶部)} \\
x[n] &= x_o[n] + x_e[n]
\end{aligned}$$

---

### 2.1.4 信号的基本运算

![信号运算](../images/ch02_signal_ops.png)

| 运算 | 定义 | 说明 |
|------|------|------|
| **位移** | $y[n] = x[n - n_0]$ | 右移(延迟)或左移(超前) |
| **反褶** | $y[n] = x[-n]$ | 以 n=0 为中心翻转 |
| **尺度变换** | $y[n] = x[Mn]$ | 抽取（下采样），M 为正整数 |
| **相加** | $y[n] = x_1[n] + x_2[n]$ | 逐点相加 |
| **相乘** | $y[n] = x_1[n] \cdot x_2[n]$ | 逐点相乘（如加窗） |

---

### 2.1.5 卷积与相关 ★

#### 线性卷积

$$y[n] = x[n] * h[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n-k]$$

![卷积运算](../images/ch02_convolution.png)

**卷积的物理意义**：
- 将输入信号与系统的"记忆"（冲激响应 $h[n]$）进行加权累加
- 是 LTI 系统**最核心的运算**
- 长度为 $L$ 和 $M$ 的两序列卷积，结果长度为 $L+M-1$

**计算步骤**：反褶 → 移位 → 相乘 → 求和

#### 互相关

$$r_{xy}[l] = \sum_{n=-\infty}^{\infty} x[n]\,y[n-l]$$

测量两个序列在不同延迟下的相似度。

#### 自相关

$$r_{xx}[l] = \sum_{n=-\infty}^{\infty} x[n]\,x[n-l]$$

用于检测信号中的周期成分。

![互相关与自相关](../images/ch02_correlation.png)

---

## 2.2 离散时间系统

### 2.2.1 系统的性质

| 性质 | 定义 | 判断方法 |
|------|------|----------|
| **线性** | $T\{ax_1+bx_2\} = aT\{x_1\}+bT\{x_2\}$ | 叠加原理 |
| **时不变** | $y[n-n_0] = T\{x[n-n_0]\}$ | 输入延迟对应输出延迟 |
| **因果性** | $y[n_0]$ 仅依赖 $x[n], n\leq n_0$ | 输出不超前于输入 |
| **稳定性** | $|x[n]|\leq B_x \Rightarrow |y[n]|\leq B_y$ | BIBO 稳定 |
| **记忆性** | $y[n]$ 仅依赖当前 $x[n]$ | 无记忆 vs 有记忆 |

### 2.2.2 LTI 系统

**线性时不变 (LTI)** 系统是 DSP 中最重要的一类系统，原因：
1. 许多实际系统可近似为 LTI
2. LTI 系统有完整成熟的数学理论
3. 可通过冲激响应 $h[n]$ **完全描述**

$$y[n] = x[n] * h[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n-k]$$

### 2.2.3 因果性与稳定性判据

- **因果性条件**：$h[n] = 0, \quad n < 0$
- **稳定性条件**：$\sum_{n=-\infty}^{\infty} |h[n]| < \infty$（绝对可和）

> 💡 **核心思想**：在 LTI 假设下，**系统 = 冲激响应**。所以整个课程的后续章节，都在研究序列的时域和频域性质——信号与系统合为一体。

---

### 本章核心公式速查

| 公式 | 含义 |
|------|------|
| $x[n] = \sum x[k]\delta[n-k]$ | δ[n] 分解 |
| $\delta[n] = \mu[n] - \mu[n-1]$ | 阶跃→抽样 |
| $y[n] = x[n] * h[n]$ | LTI 系统 I/O 关系 |
| $x[n] = x_e[n] + x_o[n]$ | 奇偶分解 |
| $\sum \|h[n]\| < \infty$ | BIBO 稳定条件 |

---

**上一章**：[第1章 引言](ch01_introduction.md) | **下一章**：[第3章 DTFT](ch03_dtft.md)
