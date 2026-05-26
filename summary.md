# 📊 数字信号处理 核心公式速查表

> 九章内容精华，一表打尽。

---

## 零、数学前置知识（Ch0）

### 复数与欧拉公式

| 公式 | 含义 |
|------|------|
| $e^{j\theta} = \cos\theta + j\sin\theta$ | 欧拉公式 |
| $\cos\theta = \frac{e^{j\theta}+e^{-j\theta}}{2}$ | 余弦→指数 |
| $z_1 z_2 = r_1 r_2 e^{j(\theta_1+\theta_2)}$ | 复数乘法 |
| $|z|^2 = z z^*$ | 模平方 |

### 傅里叶级数

| 形式 | 公式 |
|------|------|
| 三角形式 | $x(t) = a_0 + \sum [a_n\cos(n\omega_0 t) + b_n\sin(n\omega_0 t)]$ |
| 指数形式 | $x(t) = \sum c_n e^{jn\omega_0 t}$ |
| 系数 | $c_n = \frac{1}{T}\int_0^T x(t)e^{-jn\omega_0 t}dt$ |

### CTFT

| 公式 | 含义 |
|------|------|
| $X(j\Omega) = \int x(t)e^{-j\Omega t}dt$ | 正变换 |
| $\mathcal{F}\{x*h\} = X \cdot H$ | 卷积定理 |
| rect$(t/\tau) \leftrightarrow \tau\text{sinc}(\Omega\tau/2\pi)$ | 矩形↔sinc |

### 线性代数

| 公式 | 含义 |
|------|------|
| $\langle x, y \rangle = \sum x[n]y^*[n]$ | 内积 |
| $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ | 特征值 |

---

## 一、离散时间信号（Ch2）

| 公式 | 名称 |
|------|------|
| $x[n] = \sum_{k} x[k]\delta[n-k]$ | δ[n] 分解表示 |
| $\mu[n] = \sum_{k=-\infty}^{n} \delta[k]$ | 阶跃 = 抽样累加 |
| $y[n] = x[n] * h[n] = \sum_{k} x[k]h[n-k]$ | 线性卷积 |
| $x[n] = x_e[n] + x_o[n]$ | 奇偶分解 |
| $x_o[n] = \frac{1}{2}(x[n]-x[-n])$ | 奇部 |
| $x_e[n] = \frac{1}{2}(x[n]+x[-n])$ | 偶部 |
| $r_{xy}[l] = \sum x[n]y[n-l]$ | 互相关 |
| $\sum |h[n]| < \infty$ | BIBO 稳定条件 |

---

## 二、DTFT（Ch3）

| 公式 | 名称 |
|------|------|
| $X(e^{j\omega}) = \sum_{n} x[n] e^{-j\omega n}$ | DTFT 正变换 |
| $x[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi} X e^{j\omega n} d\omega$ | IDTFT |
| $Y(e^{j\omega}) = X(e^{j\omega}) H(e^{j\omega})$ | 卷积定理 |
| $\Omega_{\text{samp}} \geq 2\Omega_M$ | Nyquist 采样定理 |
| $x[n] = \sum_k x[k] \,\text{sinc}(\frac{\pi}{T}(nT-kT))$ | Sinc 插值重建 |

### 常用 DTFT 对

| $x[n]$ | $X(e^{j\omega})$ |
|--------|------------------|
| $\delta[n]$ | $1$ |
| $\alpha^n\mu[n]$ | $\frac{1}{1-\alpha e^{-j\omega}}$ |
| $\frac{\sin\omega_c n}{\pi n}$ | 理想低通（矩形） |
| $\cos(\omega_0 n)$ | $\pi[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]$ |

---

## 三、DFT / FFT（Ch4）

| 公式 | 名称 |
|------|------|
| $X[k] = \sum_{n=0}^{N-1} x[n] W_N^{kn}$ | DFT |
| $x[n] = \frac{1}{N}\sum_k X[k] W_N^{-kn}$ | IDFT |
| $W_N = e^{-j2\pi/N}$ | 旋转因子 |
| $\mathbf{X} = \mathbf{D}_N \mathbf{x}$ | DFT 矩阵形式 |
| 复杂度 $O(N\log_2 N)$ | FFT |
| $N_{\text{conv}} \geq L+M-1$ | 循环卷积避混叠 |

### DFT 性质

| 性质 | 时域 | 频域 |
|------|------|------|
| 循环时移 | $x[(n-m)_N]$ | $W^{km}X[k]$ |
| 循环卷积 | $x_1 \circledast_N x_2$ | $X_1 X_2$ |
| Parseval | $\sum|x|^2$ | $\frac{1}{N}\sum|X|^2$ |

---

## 四、Z 变换（Ch5）

| 公式 | 名称 |
|------|------|
| $X(z) = \sum_{n} x[n] z^{-n}$ | Z 变换 |
| $z = r e^{j\omega}$ | 极坐标表示 |
| $\alpha^n\mu[n] \leftrightarrow \frac{1}{1-\alpha z^{-1}}$ | 最重要变换对 |
| $\text{ROC: } |z| > |\alpha|$ | 因果序列 ROC |
| $x_1 * x_2 \leftrightarrow X_1 X_2$ | 卷积定理 |
| 所有 $\|p_i\| < 1$ | 稳定条件 |

### ROC 快速判断

| 序列类型 | ROC |
|---------|-----|
| 有限长 | 整个 z 平面（可能除 0, ∞） |
| 右边（因果） | $\|z\| > R_+$（圆外） |
| 左边（反因果） | $\|z\| < R_-$（圆内） |
| 双边 | $R_1 < \|z\| < R_2$（环） |

---

## 五、系统分析（Ch6）

| 公式 | 含义 |
|------|------|
| $H(e^{j\omega}) = \|H\| e^{j\theta(\omega)}$ | 频率响应 |
| $\theta(\omega) = -\omega\tau$ | 线性相位 |
| $\|H_{\text{ap}}\| = 1$ | 全通系统 |
| $H(z) = H_{\min} \cdot H_{\text{ap}}$ | 最小相位分解 |
| ROC 含单位圆 | 稳定 |

---

## 六、滤波器设计（Ch7）

| 方法 | 公式 |
|------|------|
| 窗函数法 | $h[n] = h_{\text{ideal}}[n] \cdot w[n]$ |
| 双线性变换 | $s = \frac{2}{T}\frac{1-z^{-1}}{1+z^{-1}}$ |

### 窗函数速查

| 窗 | 过渡带 | 阻带衰减 |
|----|:---:|:---:|
| 矩形 | 窄 | ~21 dB |
| 汉明 | 中 | ~53 dB |
| 布莱克曼 | 宽 | ~74 dB |
| 凯撒 | 可调 | 可调 |

---

## 七、滤波器实现（Ch8）

| 公式 | 含义 |
|------|------|
| $y[n] = \sum b_k x[n-k] - \sum a_k y[n-k]$ | 差分方程 |
| $H(z) = \prod H_k(z)$ | 级联型 |
| $\sigma_e^2 \approx 2^{-2B}/12$ | 量化噪声方差 |

---

## 🎯 五大核心变换关系总表

| 变换 | 时域 | 频/复频域 | 关键特性 |
|------|:----:|:--------:|------|
| **CTFT** | 连续非周期 | 连续非周期 | 理论基础 |
| **DTFT** | 离散非周期 | 连续周期 (2π) | 频域连续 |
| **DFT** | 离散周期 | 离散周期 | **计算机可实现** |
| **Z** | 离散 | 复平面 | 收敛域概念 |
| **FFT** | — | — | DFT 的快速算法 |

---

## 📐 关键数学常数与关系

$$\begin{aligned}
\omega &= \Omega T_s = \frac{2\pi\Omega}{\Omega_s} \quad &\text{(归一化频率)}\\
W_N &= e^{-j2\pi/N} \quad &\text{(旋转因子)}\\
e^{j\theta} &= \cos\theta + j\sin\theta \quad &\text{(欧拉公式)}\\
\text{sinc}(x) &= \frac{\sin(\pi x)}{\pi x} \quad &\text{(Sinc函数)}
\end{aligned}$$

---

> 📚 返回 [课程主页](../README.md)
