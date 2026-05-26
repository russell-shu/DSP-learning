# 第3章：离散时间傅里叶变换 (DTFT)

> 本章回答的核心问题：**离散时间信号的频谱长什么样？如何从频域分析信号？**

---

## 3.1 从 CTFT 到 DTFT

### 3.1.1 傅里叶变换的用处

以 **2010 世界杯"呜呜祖拉"噪声消除**为例：

![呜呜祖拉滤波](../images/ch03_vuvuzela.png)

> 人声频率范围 50~500 Hz，呜呜祖拉噪声在高频。通过频域滤波（低通），可以将噪声与人声分离。

**核心思路**：时域 → 频域变换 → 滤除噪声成分 → 反变换回时域

---

### 3.1.2 连续时间傅里叶变换 (CTFT) 回顾

$$F(j\Omega) = \int_{-\infty}^{+\infty} f(t)\, e^{-j\Omega t}\, dt$$

物理意义：**将任意信号表示为不同频率正弦波的加权叠加**。

### 3.1.3 从 CTFT 推导 DTFT

对连续信号等间隔采样：$x_p(t) = \sum_{n=-\infty}^{\infty} x_a(t)\,\delta(t-nT)$

对其做 CTFT，令 $\omega = \Omega T$（归一化频率），得到：

$$\boxed{X(e^{j\omega}) \triangleq \sum_{n=-\infty}^{+\infty} x[n]\, e^{-j\omega n}}$$

| 对比 | CTFT | DTFT |
|------|------|------|
| **运算** | 积分 $\int$ | 求和 $\sum$ |
| **时域** | 连续非周期 | 离散非周期 |
| **频域** | 连续非周期 | **连续周期** (周期=2π) |
| **频率参数** | Ω (弧度/秒) | ω (弧度/样本), ω=ΩT |

**例子**：因果实指数序列 $x[n] = \alpha^n \mu[n]\;(|\alpha| < 1)$ 的 DTFT：

$$X(e^{j\omega}) = \frac{1}{1 - \alpha e^{-j\omega}}$$

![指数序列DTFT](../images/ch03_dtft_exponential.png)

---

### 3.1.4 实例：相机自动对焦

> 图像 = 二维离散信号  
> 清晰图像 → 高频成分多（尖锐边缘）  
> 模糊图像 → 低频成分多

**算法流程**：
1. 对图像做傅里叶变换
2. 计算高频能量
3. 调整焦距，使高频能量最大化
4. 最佳焦距 = 高频能量峰值位置

---

## 3.2 逆 DTFT 与收敛性

### 3.2.1 逆 DTFT (IDTFT)

$$x[n] = \frac{1}{2\pi} \int_{-\pi}^{\pi} X(e^{j\omega})\, e^{j\omega n}\, d\omega$$

这是一个**正交变换对**——正变换从时域到频域，逆变换从频域回到时域，信息无损失。

### 3.2.2 DTFT 的收敛性

| 序列类型 | 一致收敛 | 均方收敛 | 需引入 δ(ω) |
|---------|:---:|:---:|:---:|
| **绝对可和** ($\sum|x[n]|<\infty$) | ✅ | ✅ | ❌ |
| **平方可和** ($\sum|x[n]|^2<\infty$) | ❌ | ✅ | ❌ |
| **非可和**（如常数列） | ❌ | ❌ | ✅ |

**典型示例——Sinc 序列**：

![Sinc序列和理想低通](../images/ch03_dtft_sinc.png)

$$h_{LP}[n] = \frac{\sin\omega_c n}{\pi n} \longleftrightarrow H_{LP}(e^{j\omega}) = \begin{cases} 1, & |\omega| \leq \omega_c \\ 0, & \omega_c < |\omega| \leq \pi \end{cases}$$

> Sinc 序列平方可和但非绝对可和，其 DTFT 以**均方收敛**方式逼近理想低通（存在 Gibbs 现象）。

---

## 3.3 DTFT 的性质和定理

### 3.3.1 基本性质

**表示形式**：
- 笛卡尔坐标：$X(e^{j\omega}) = X_{re}(e^{j\omega}) + jX_{im}(e^{j\omega})$
- 极坐标：$X(e^{j\omega}) = |X(e^{j\omega})| e^{j\theta(\omega)}$

**核心性质**：
- **连续性**：$X(e^{j\omega})$ 关于 ω 连续
- **周期性**：$X(e^{j(\omega+2\pi)}) = X(e^{j\omega})$

**实序列的对称性**（共轭对称）：
$$X(e^{j\omega}) = X^*(e^{-j\omega})$$

由此推出：实部偶对称 | 虚部奇对称 | 幅度偶对称 | 相位奇对称

### 3.3.2 常用定理

| 定理 | 序列 | DTFT |
|------|------|------|
| **线性** | $a x[n] + b y[n]$ | $a X(e^{j\omega}) + b Y(e^{j\omega})$ |
| **时移** | $x[n-n_0]$ | $e^{-j\omega n_0} X(e^{j\omega})$ |
| **频移** | $e^{j\omega_0 n} x[n]$ | $X(e^{j(\omega-\omega_0)})$ |
| **卷积 ★** | $x[n] * y[n]$ | $X(e^{j\omega}) Y(e^{j\omega})$ |
| **调制** | $x[n] y[n]$ | $\frac{1}{2\pi} X(e^{j\omega}) \circledast Y(e^{j\omega})$ |
| **Parseval** | $\sum x[n]y^*[n]$ | $\frac{1}{2\pi}\int X Y^* d\omega$ |
| **差分** | $x[n]-x[n-1]$ | $(1-e^{-j\omega})X(e^{j\omega})$ |

> 🔑 **最重要的定理——卷积定理**：时域卷积 ⇔ 频域相乘  
> 这使得滤波操作在频域变得异常简单：$Y(e^{j\omega}) = X(e^{j\omega}) \cdot H(e^{j\omega})$

---

## 3.4 典型序列的 DTFT 变换对

| 序列 $x[n]$ | DTFT $X(e^{j\omega})$ |
|:-----------:|:----------------------|
| $\delta[n]$ | $1$ |
| $1,\;-\infty<n<\infty$ | $\sum_k 2\pi\delta(\omega+2\pi k)$ |
| $\mu[n]$ | $\frac{1}{1-e^{-j\omega}} + \sum_k \pi\delta(\omega+2\pi k)$ |
| $e^{j\omega_0 n}$ | $\sum_k 2\pi\delta(\omega-\omega_0+2\pi k)$ |
| $\alpha^n\mu[n],\|\alpha\|<1$ | $\frac{1}{1-\alpha e^{-j\omega}}$ |
| $\frac{\sin\omega_c n}{\pi n}$ | 理想低通 (矩形) |

---

## 3.5 采样与重建 ★★★

### 3.5.1 采样过程的数学描述

采样 = 信号 × 脉冲串：

$$g_p(t) = g_a(t) \cdot \sum_{n=-\infty}^{\infty} \delta(t-nT)$$

频域效果：**原频谱以采样频率为间隔进行周期延拓**：

$$G_p(j\Omega) = \frac{1}{T} \sum_{k=-\infty}^{\infty} G_a(j(\Omega - k\Omega_{\text{samp}}))$$

![频域采样与延拓](../images/ch03_freq_domain_sampling.png)

### 3.5.2 奈奎斯特采样定理

> **Nyquist 条件**：采样频率 $\Omega_{\text{samp}} \geq 2\Omega_M$（$\Omega_M$ 为信号最高频率）

| 条件 | 结果 |
|------|------|
| $\Omega_{\text{samp}} \geq 2\Omega_M$ | ✅ 无混叠，可完美重建 |
| $\Omega_{\text{samp}} < 2\Omega_M$ | ❌ 频谱混叠，无法重建 |

![采样定理示意图](../images/ch03_sampling_theorem.png)

**实际例子**：
- 语音信号最高频率 ≈ 3.4 kHz → 采样率 8 kHz
- CD 音质：人耳上限 20 kHz → 采样率 44.1 kHz

### 3.5.3 信号重建 — Sinc 插值

通过理想低通滤波器（截止频率 $\Omega_{\text{samp}}/2$）恢复原信号：

$$\hat{g}_a(t) = \sum_{n=-\infty}^{\infty} x[n] \cdot \text{sinc}\left(\frac{\pi}{T}(t-nT)\right)$$

即每个采样点乘以一个平移的 Sinc 函数再求和：

![Sinc插值重建](../images/ch03_reconstruction.png)

### 3.5.4 抗混叠滤波器

完整的采样系统：

```
模拟信号 → [抗混叠低通滤波器] → [采样器] → [DSP处理] → [重构滤波器] → 输出
```

> ⚠️ 对于非带限信号，采样前**必须先低通滤波**限制带宽，否则必然发生混叠！

---

### 本章核心公式速查

| 公式 | 含义 |
|------|------|
| $X(e^{j\omega}) = \sum x[n]e^{-j\omega n}$ | DTFT 正变换 |
| $x[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi} X e^{j\omega n} d\omega$ | DTFT 逆变换 |
| $\mathcal{F}\{x*h\} = X \cdot H$ | 卷积定理 |
| $\Omega_{\text{samp}} \geq 2\Omega_M$ | Nyquist 条件 |
| $\hat{g}_a(t) = \sum x[n]\text{sinc}(\frac{\pi}{T}(t-nT))$ | Sinc 插值重建 |

---

**上一章**：[第2章 时域信号与系统](ch02_signals_and_systems.md) | **下一章**：[第4章 DFT](ch04_dft.md)
