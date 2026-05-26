# 第4章：离散傅里叶变换 (DFT)

> DTFT 的频谱是**连续**的，计算机无法直接处理。  
> DFT 在 DTFT 的频率轴上采样，得到**时域和频域都离散**的变换——这才是数字处理中真正使用的工具。

---

## 4.1 从 DTFT 到 DFT

### 4.1.1 DTFT 的局限

$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n] e^{-j\omega n}$$

- ω 是连续变量 → 计算机只能处理有限离散点
- 无限求和 → 只能处理有限长序列

### 4.1.2 频域采样 → DFT

对 DTFT 在 $[0, 2\pi)$ 上等间隔采样 N 个点：

$$\omega_N[k] = \frac{2\pi k}{N}, \quad k = 0, 1, \ldots, N-1$$

定义旋转因子 $W_N = e^{-j2\pi/N}$，则：

$$X[k] = \sum_{n=0}^{N-1} x[n] W_N^{kn}$$

![DTFT vs DFT](../images/ch04_dtft_vs_dft.png)

> **关键结论**：频域采样 ⇔ 时域周期延拓！  
> 序列长度 $L \leq N$ → 不混叠；$L > N$ → 时域混叠

### 4.1.3 DFT 变换对

**正变换 (DFT)**：

$$\boxed{X[k] = \sum_{n=0}^{N-1} x[n] W_N^{kn}, \quad k = 0, \ldots, N-1}$$

**逆变换 (IDFT)**：

$$\boxed{x[n] = \frac{1}{N} \sum_{k=0}^{N-1} X[k] W_N^{-kn}, \quad n = 0, \ldots, N-1}$$

### 4.1.4 从 DFT 恢复 DTFT — 频域插值

已知 N 点 DFT 值 $X[k]$，可重建连续 DTFT：

$$X(e^{j\omega}) = \sum_{k=0}^{N-1} X[k] \cdot \Phi\left(\omega - \frac{2\pi k}{N}\right)$$

其中插值函数：

$$\Phi(\omega) = \frac{\sin(N\omega/2)}{N\sin(\omega/2)} e^{-j\frac{N-1}{2}\omega}$$

**时域补零 (Zero-Padding)**：对短序列末尾补零再做 N 点 DFT，相当于频域提高采样密度：

![补零效果](../images/ch04_zero_padding.png)

> 💡 补零增加的是**频域显示分辨率**，不是物理频率分辨率。要真正提高分辨率，需要更长的观测时间（更多数据点）。

### 4.1.5 DFT 的矩阵形式

$$\mathbf{X} = \mathbf{D}_N \cdot \mathbf{x}$$

其中 DFT 矩阵 $\mathbf{D}_N \in \mathbb{C}^{N\times N}$，元素为 $[\mathbf{D}_N]_{kn} = W_N^{kn}$。

且满足**归一化正交性**：$\mathbf{D}_N^H \mathbf{D}_N = N \cdot \mathbf{I}$ （单位矩阵的N倍）

**例子**：4点 DFT 计算 $x[n] = [1, 0, 1, 2]$

$$W_4 = e^{-j\pi/2} = -j$$

$$\begin{aligned} X[0] &= 1+0+1+2 = 4 \\ X[1] &= 1 + 0\cdot(-j) + 1\cdot(-1) + 2\cdot j = 1+j \\ X[2] &= 1+0+1\cdot(-1)^2+2\cdot(-1)^3 = 2 \\ X[3] &= 1+0\cdot j + 1\cdot(-1) + 2\cdot(-j) = 1-j \end{aligned}$$

---

## 4.2 DFT 的性质和定理

### 主要性质

| 性质 | 时域 | 频域 |
|------|------|------|
| **线性** | $ax_1[n]+bx_2[n]$ | $aX_1[k]+bX_2[k]$ |
| **循环时移** | $x[(n-m)_N]$ | $W_N^{km}X[k]$ |
| **循环频移** | $W_N^{-ln}x[n]$ | $X[(k-l)_N]$ |
| **共轭对称** | $x^*[n]$ | $X^*[(-k)_N]$ |
| **循环卷积 ★** | $x_1[n] \circledast_N x_2[n]$ | $X_1[k] X_2[k]$ |
| **Parseval** | $\sum|x[n]|^2$ | $\frac{1}{N}\sum|X[k]|^2$ |

> ⚠️ DFT 的卷积是**循环卷积**！要实现线性卷积需补零到 $L+M-1$ 长度。

---

## 4.3 DFT 的应用

### 4.3.1 频谱分析 — 频谱泄露

![频谱泄露](../images/ch04_spectral_leakage.png)

**原因**：对信号截断（加矩形窗）→ 频谱从单根谱线扩散为 sinc 形状

**解决方法**：
- 使用非矩形窗（Hamming, Blackman 等）
- 增加观测长度（提高物理分辨率）
- 补零（提高显示分辨率）

### 4.3.2 基于 DFT 的快速卷积

对于长序列卷积，用 FFT 实现比直接计算快得多：

$$y[n] = x[n] * h[n] = \text{IFFT}\{\text{FFT}\{x\} \cdot \text{FFT}\{h\}\}$$

**处理长序列**的分段方法：
- **重叠相加法 (Overlap-Add)**：分段 → 各自和 $h[n]$ 卷积 → 重叠部分相加
- **重叠保留法 (Overlap-Save)**：分段含重叠 → 各自循环卷积 → 丢弃坏点

---

## 4.4 快速傅里叶变换 (FFT) ★

### 4.4.1 为什么需要 FFT？

| 算法 | 复杂度 | N=1024 时运算量 |
|------|:------:|:--------------:|
| 直接 DFT | $O(N^2)$ | ~1,000,000 次 |
| FFT (Cooley-Tukey) | $O(N\log_2 N)$ | ~10,000 次 |

**加速 ~100 倍！** N 越大优势越明显。

![FFT速度对比](../images/ch04_fft_speed.png)

### 4.4.2 FFT 的核心思想：分治

**时间抽取 (DIT) FFT**：

将 N 点 DFT 分解为两个 N/2 点 DFT：

- $x[2r]$ → 偶数下标 → N/2 点 DFT
- $x[2r+1]$ → 奇数下标 → N/2 点 DFT
- 用蝶形运算合并结果

**蝴蝶运算**（FFT 的基本单元）：

```
  A ──┬───── A + W·B
      │  W
  B ──┼───── A - W·B
```

### 4.4.3 FFT 的应用场景

- 🛰️ 雷达信号处理（距离-多普勒成像）
- 📷 图像压缩（JPEG 基于 DCT，与 FFT 同族）
- 🏥 医学成像（CT/MRI 重建）
- 📡 OFDM 通信系统（4G/5G/WiFi）
- 🎵 音频频谱分析、均衡器

---

### 本章核心公式速查

| 公式 | 含义 |
|------|------|
| $X[k] = \sum_{n=0}^{N-1} x[n] W_N^{kn}$ | DFT 正变换 |
| $x[n] = \frac{1}{N}\sum X[k] W_N^{-kn}$ | IDFT 逆变换 |
| $\mathbf{D}_N^H \mathbf{D}_N = N\mathbf{I}$ | DFT 矩阵正交性 |
| $O(N\log_2 N)$ | FFT 复杂度 |
| $N_{\text{conv}} \geq L+M-1$ | 线性卷积所需 DFT 长度 |

---

**上一章**：[第3章 DTFT](ch03_dtft.md) | **下一章**：[第5章 Z变换](ch05_z_transform.md)
