# 第0章：高等数学前置知识

> 工欲善其事，必先利其器。本章梳理学习 DSP 必需的四大数学基础。  
> 如果这些内容你已熟悉，可快速浏览后直接进入第1章。

---

## 0.1 复数与欧拉公式 ★★★

复数是 DSP 的**语言**——从 DTFT 到 Z 变换，处处离不开复数。

### 复数的三种表示

| 形式 | 表达式 | 适用场景 |
|------|--------|----------|
| **代数形式** | $z = a + jb$ | 加减运算 |
| **极坐标形式** | $z = r \angle \theta$ | 幅度/相位概念 |
| **指数形式** | $z = r e^{j\theta}$ | 乘除、微积分 |

其中：$r = |z| = \sqrt{a^2 + b^2}$，$\theta = \arctan(b/a)$

![欧拉公式](../images/ch00_euler.png)

### 欧拉公式 — 最重要的桥梁

$$\boxed{e^{j\theta} = \cos\theta + j\sin\theta}$$

| 推论 | 公式 |
|------|------|
| 余弦 | $\cos\theta = \frac{e^{j\theta} + e^{-j\theta}}{2}$ |
| 正弦 | $\sin\theta = \frac{e^{j\theta} - e^{-j\theta}}{2j}$ |
| 共轭 | $z^* = a - jb = re^{-j\theta}$ |
| 模平方 | $|z|^2 = z z^* = a^2 + b^2$ |

> 💡 **DSP 中的意义**：正弦信号 $\cos(\omega n)$ 可以表示为 $e^{j\omega n}$ 的实部，  
> 从而将三角运算转化为简洁的指数运算——这正是傅里叶分析的精髓。

### 复数运算速查

$$\begin{aligned}
z_1 \cdot z_2 &= r_1 r_2 e^{j(\theta_1 + \theta_2)} \quad &\text{乘法：模相乘，角相加} \\
z_1 / z_2 &= \frac{r_1}{r_2} e^{j(\theta_1 - \theta_2)} \quad &\text{除法：模相除，角相减} \\
z^n &= r^n e^{jn\theta} \quad &\text{幂运算（棣莫弗定理）}
\end{aligned}$$

---

## 0.2 傅里叶级数 ★★★

> 核心思想：**任何周期信号都可以表示为一系列正弦波的加权和**。  
> 这就是傅里叶分析的灵魂，也是整个 DSP 频域分析的起点。

### 三角形式

周期为 $T$ 的信号 $x(t)$：

$$x(t) = a_0 + \sum_{n=1}^{\infty} \left[a_n \cos(n\omega_0 t) + b_n \sin(n\omega_0 t)\right]$$

其中基频 $\omega_0 = 2\pi/T$，系数为：

$$\begin{aligned}
a_0 &= \frac{1}{T} \int_{0}^{T} x(t)\,dt \\
a_n &= \frac{2}{T} \int_{0}^{T} x(t)\cos(n\omega_0 t)\,dt \\
b_n &= \frac{2}{T} \int_{0}^{T} x(t)\sin(n\omega_0 t)\,dt
\end{aligned}$$

### 指数形式（DSP 中最常用）

利用欧拉公式合并 sin/cos，得到更简洁的指数形式：

$$\boxed{x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}}$$

$$c_n = \frac{1}{T} \int_{0}^{T} x(t) e^{-jn\omega_0 t}\,dt$$

> 🔑 $c_n$ 就是**频谱系数**，$|c_n|$ 是幅度谱，$\angle c_n$ 是相位谱。

### 方波的傅里叶级数 — Gibbs 现象

![方波傅里叶级数](../images/ch00_fourier_series_square.png)

$$x(t) = \frac{4}{\pi}\sum_{k=1,3,5,\ldots}^{\infty} \frac{1}{k}\sin(k\omega_0 t)$$

> ⚠️ **Gibbs 现象**：在不连续点处，有限项傅里叶级数会出现约 9% 的过冲。  
> 无论取多少项，这个过冲都不会消失——对应 DSP 中的**频谱泄露**问题。

### 锯齿波的傅里叶级数

![锯齿波](../images/ch00_fourier_series_sawtooth.png)

$$x(t) = \frac{2}{\pi}\sum_{n=1}^{\infty} \frac{(-1)^{n+1}}{n}\sin(n\omega_0 t)$$

### 从时域到频域 — 频谱的诞生

![频谱示意图](../images/ch00_freq_spectrum.png)

傅里叶级数的本质：把时域的"波形图"变成频域的"频谱图"。

| 时域 | 频域 |
|------|------|
| 横轴：时间 $t$ | 横轴：频率 $f$ 或 $\omega$ |
| 纵轴：信号幅度 | 纵轴：频谱系数 |
| 波形叠加 | 离散谱线 |

> 💡 **这是 DSP 最重要的思维转换**：时域里复杂的波形叠加 → 频域里简单的几条谱线！

---

## 0.3 连续时间傅里叶变换 (CTFT) ★★

当信号**不是周期信号**时，傅里叶级数推广为傅里叶变换：

### 变换对

$$\boxed{X(j\Omega) = \int_{-\infty}^{+\infty} x(t)\, e^{-j\Omega t}\, dt}$$

$$\boxed{x(t) = \frac{1}{2\pi}\int_{-\infty}^{+\infty} X(j\Omega)\, e^{j\Omega t}\, d\Omega}$$

**物理意义**：非周期信号包含**连续分布**的所有频率分量。$|X(j\Omega)|$ 表示各频率的"含量"。

### 典型变换对

![CTFT示例](../images/ch00_ctft_pairs.png)

| 时域 $x(t)$ | 频域 $X(j\Omega)$ | 特点 |
|:-----------:|:-----------------:|------|
| 矩形脉冲 rect$(t/\tau)$ | $\tau \cdot \text{sinc}(\Omega\tau/2\pi)$ | 时域有限 → 频域无限 |
| 指数衰减 $e^{-at}u(t)$ | $\frac{1}{a+j\Omega}$ | 常见于物理系统 |
| 冲激函数 $\delta(t)$ | $1$ | 频谱平坦（全频带） |
| 常数 $1$ | $2\pi\delta(\Omega)$ | 只有直流分量 |

### CTFT 核心性质（与 DSP 对应的部分）

| 性质 | 公式 | DSP 对应 |
|------|------|----------|
| **线性** | $\mathcal{F}\{ax+by\} = aX + bY$ | Ch3 DTFT 定理 |
| **时移** | $\mathcal{F}\{x(t-t_0)\} = e^{-j\Omega t_0}X$ | Ch2 信号延迟 |
| **卷积 ★** | $\mathcal{F}\{x*h\} = X \cdot H$ | Ch2 系统分析 |
| **Parseval** | $\int|x|^2dt = \frac{1}{2\pi}\int|X|^2d\Omega$ | Ch3 能量守恒 |

### Sinc 函数的记忆

$$\text{sinc}(x) = \frac{\sin(\pi x)}{\pi x}$$

| $x$ | $\text{sinc}(x)$ |
|:---:|:---:|
| 0 | 1 (极限) |
| ±1, ±2, … | 0 |
| 主瓣宽度 | 2 |

> Sinc 函数是 DSP 中最重要的"形状"之一——从理想低通滤波器到信号重建，无处不在。

---

## 0.4 线性代数基础 ★★

离散信号本质上是**向量**，变换本质上是**矩阵乘法**。

### 向量与内积

信号序列 $x[n]$ 即向量 $\mathbf{x} = [x[0], x[1], \ldots, x[N-1]]^T$

**内积定义**：
$$\langle \mathbf{x}, \mathbf{y} \rangle = \sum_{n=0}^{N-1} x[n] y^*[n]$$

![内积与正交](../images/ch00_inner_product.png)

**几何意义**：内积 = 投影长度 × 参考向量长度  
- 内积为零 → 两向量正交（垂直）
- 傅里叶基 $\{e^{j\omega n}\}$ 在不同频率 $\omega$ 下**相互正交** ← 这正是频谱分解可行的数学基础！

### DFT 的矩阵视角

第4章的 DFT 本质上是一个矩阵乘法：

$$\begin{bmatrix} X[0] \\ X[1] \\ \vdots \\ X[N-1] \end{bmatrix} =
\begin{bmatrix}
1 & 1 & 1 & \cdots & 1 \\
1 & W_N & W_N^2 & \cdots & W_N^{N-1} \\
1 & W_N^2 & W_N^4 & \cdots & W_N^{2(N-1)} \\
\vdots & \vdots & \vdots & \ddots & \vdots \\
1 & W_N^{N-1} & W_N^{2(N-1)} & \cdots & W_N^{(N-1)^2}
\end{bmatrix}
\begin{bmatrix} x[0] \\ x[1] \\ \vdots \\ x[N-1] \end{bmatrix}$$

其中 $W_N = e^{-j2\pi/N}$ 为旋转因子。

> 💡 DFT 矩阵 $\mathbf{D}_N$ 是正交矩阵（乘以归一化因子），所以 IDFT 就是乘以共轭转置。

### 特征值与特征向量

$$\mathbf{A}\mathbf{v} = \lambda \mathbf{v}$$

![特征向量](../images/ch00_linear_algebra.png)

**DSP 中的应用**：
- 矩阵 $\mathbf{A}$ 作用于向量 $\mathbf{v}$，仅缩放 $\lambda$ 倍，不改变方向
- 正弦信号 $e^{j\omega n}$ 是 LTI 系统的**特征函数**： $$T\{e^{j\omega n}\} = H(e^{j\omega}) \cdot e^{j\omega n}$$

> 🔑 这就是为什么我们能用频率响应 $H(e^{j\omega})$ 描述系统——输入复正弦，输出只是被 $H(e^{j\omega})$ 缩放了！

### 基变换

任意向量在新基下的坐标：
$$\mathbf{x} = c_1\mathbf{b}_1 + c_2\mathbf{b}_2 + \cdots + c_N\mathbf{b}_N$$

$$c_n = \langle \mathbf{x}, \mathbf{b}_n \rangle \quad (\text{当基向量正交归一})$$

**DSP 对应**：傅里叶变换 = 将信号从"时域基"（$\delta[n-k]$）变换到"频域基"（$e^{j\omega n}$）

---

## 0.5 卷积 — 信号处理的"乘法" ★

### 连续卷积

$$y(t) = x(t) * h(t) = \int_{-\infty}^{+\infty} x(\tau)\, h(t-\tau)\, d\tau$$

![连续卷积](../images/ch00_convolution_continuous.png)

### 卷积的直觉理解

```
输入 x(t)  →  ┌──────────┐  →  输出 y(t)
              │ 系统 h(t) │
              └──────────┘

y(t) = 每个时刻的输入 × 系统的"记忆"（冲激响应）按时间累加
```

**三步法计算卷积**：
1. **翻转**：$h(\tau) \to h(-\tau)$
2. **平移**：$h(-\tau) \to h(t-\tau)$
3. **相乘积分**：$\int x(\tau)h(t-\tau)d\tau$

> 离散卷积只在第2章中出现，但概念完全一样——把积分换成求和即可。

---

## 0.6 四大概念的联系图

```
                    复数 / 欧拉公式
                          │
                ┌─────────┼─────────┐
                ▼         ▼         ▼
          傅里叶级数   内积/正交   卷积定理
          (周期→离散谱) (投影分解)  (时频域桥梁)
                │         │         │
                └─────────┼─────────┘
                          ▼
                ┌─────────────────┐
                │   DSP 频域分析  │
                │  DTFT / DFT / Z │
                └─────────────────┘
```

| 概念 | 在 DSP 中的角色 | 对应章节 |
|------|:-------------:|:------:|
| **复数 + 欧拉公式** | 信号的频域语言 | Ch2-5 |
| **傅里叶级数** | 频谱概念的起源 | Ch3 |
| **CTFT** | DTFT 的前身 | Ch3.1 |
| **线性代数（内积）** | DFT 的数学本质 | Ch4 |
| **线性代数（特征值）** | 正弦是 LTI 的特征函数 | Ch6 |
| **卷积** | LTI 系统 I/O 核心运算 | Ch2 |

---

## 📌 本章要点

- **欧拉公式** $e^{j\theta}=\cos\theta+j\sin\theta$ 是频域分析的基石
- **傅里叶级数**告诉我们：周期信号 = 正弦波叠加（离散频谱）
- **CTFT** 是傅里叶级数的非周期推广（连续频谱）
- **内积/正交性**是傅里叶分解可行的数学保证
- **卷积**是 LTI 系统的输入输出关系，时域卷积 = 频域相乘
- 正弦信号 $e^{j\omega n}$ 是 LTI 系统的**特征函数**

---

**下一步**：[第1章：引言 — 走进数字信号处理](ch01_introduction.md)
