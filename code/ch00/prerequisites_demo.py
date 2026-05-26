"""
第0章：高等数学前置知识 - 可视化演示
涵盖：欧拉公式、傅里叶级数、连续傅里叶变换、线性代数
"""
import numpy as np
import matplotlib.pyplot as plt

OUTPUT_DIR = '../../images'

def save(fig, name):
    fig.savefig(f'{OUTPUT_DIR}/{name}', dpi=150, bbox_inches='tight')
    plt.close(fig)

def plot_euler_formula():
    """复平面上的欧拉公式 e^{jθ} = cosθ + j sinθ"""
    theta = np.linspace(0, 2*np.pi, 300)
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # 左：单位圆
    axes[0].plot(np.cos(theta), np.sin(theta), 'b-', linewidth=2)
    axes[0].axhline(y=0, color='k', linewidth=0.5)
    axes[0].axvline(x=0, color='k', linewidth=0.5)
    
    # 标注几个关键角度
    for angle, label in [(0, '0'), (np.pi/4, 'π/4'), (np.pi/2, 'π/2'),
                          (np.pi, 'π'), (3*np.pi/2, '3π/2')]:
        axes[0].annotate(label, (np.cos(angle)*1.1, np.sin(angle)*1.1),
                        fontsize=9, ha='center')
    
    # 标注 e^{jθ}
    ax_ang = np.pi/3
    axes[0].arrow(0, 0, np.cos(ax_ang)*0.9, np.sin(ax_ang)*0.9,
                 head_width=0.06, head_length=0.08, fc='r', ec='r', linewidth=2)
    axes[0].text(np.cos(ax_ang)*0.5, np.sin(ax_ang)*0.5+0.1,
                'e^{jθ}', color='r', fontsize=12)
    
    axes[0].set_xlim(-1.5, 1.5); axes[0].set_ylim(-1.5, 1.5)
    axes[0].set_aspect('equal'); axes[0].set_xlabel('Re'); axes[0].set_ylabel('Im')
    axes[0].set_title("Euler's Formula: e^{jθ}=cosθ+jsinθ")
    axes[0].grid(True, alpha=0.3)
    
    # 中：cos 和 sin 分解
    t = np.linspace(0, 4*np.pi, 400)
    axes[1].plot(t, np.cos(t), 'b-', linewidth=1.5, label='Re: cos(θ)')
    axes[1].plot(t, np.sin(t), 'r--', linewidth=1.5, label='Im: sin(θ)')
    axes[1].axhline(y=0, color='k', linewidth=0.5)
    axes[1].set_xlabel('θ'); axes[1].set_ylabel('Value')
    axes[1].set_title('Real & Imaginary Parts')
    axes[1].legend(); axes[1].grid(True, alpha=0.3)
    
    # 右：复数极坐标表示
    r_vals = [0.5, 1.0, 1.3]
    thetas = [np.pi/6, np.pi/3, 2*np.pi/3]
    for r, th in zip(r_vals, thetas):
        axes[2].arrow(0, 0, r*np.cos(th), r*np.sin(th),
                     head_width=0.05, head_length=0.06, fc='purple', ec='purple')
        axes[2].text(r*np.cos(th)*1.1, r*np.sin(th)*1.1,
                    f'{r}e^(j{th/np.pi:.1f}π)', fontsize=9, color='purple')
    axes[2].axhline(y=0, color='k', linewidth=0.3)
    axes[2].axvline(x=0, color='k', linewidth=0.3)
    axes[2].set_xlim(-1.5, 1.5); axes[2].set_ylim(-1.5, 1.5)
    axes[2].set_aspect('equal'); axes[2].set_xlabel('Re'); axes[2].set_ylabel('Im')
    axes[2].set_title('Polar Form: z = r·e^{jθ}')
    axes[2].grid(True, alpha=0.2)
    
    fig.tight_layout()
    save(fig, 'ch00_euler.png')

def plot_fourier_series_square():
    """傅里叶级数：方波的谐波叠加逼近"""
    T = 2.0
    t = np.linspace(-T, T, 1000)
    
    # 理想方波
    square = np.where((t % (2*T)) < T, 1.0, -1.0)
    
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    
    terms_list = [1, 3, 7, 21]
    
    for ax, N in zip(axes.flat, terms_list):
        fs = np.zeros_like(t)
        for k in range(1, N+1, 2):
            fs += (4/(np.pi*k)) * np.sin(2*np.pi*k*t/T)
        
        ax.plot(t, fs, 'b-', linewidth=1.5, label=f'{N} harmonics')
        ax.plot(t, square, 'r--', linewidth=1, alpha=0.5, label='Ideal square')
        ax.set_title(f'Fourier Series: {N} Harmonics')
        ax.set_xlabel('t'); ax.set_ylabel('Amplitude')
        ax.set_ylim(-1.8, 1.8); ax.legend(fontsize=8); ax.grid(True, alpha=0.3)
    
    fig.suptitle('Square Wave: Gibbs Phenomenon (Overshoot at Discontinuities)', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch00_fourier_series_square.png')

def plot_fourier_series_sawtooth():
    """傅里叶级数：锯齿波"""
    T = 2.0
    t = np.linspace(0, 2*T, 800)
    saw = 2*(t % T)/T - 1
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    
    for ax, N in zip(axes, [2, 5, 15]):
        fs = np.zeros_like(t)
        for k in range(1, N+1):
            fs += (2/np.pi) * (-1)**(k+1) * np.sin(2*np.pi*k*t/T) / k
        
        ax.plot(t, fs, 'b-', linewidth=1.5, label=f'{N} terms')
        ax.plot(t, saw, 'r--', linewidth=1, alpha=0.4, label='Ideal sawtooth')
        ax.set_title(f'N={N} Harmonics'); ax.legend(fontsize=8)
        ax.set_xlabel('t'); ax.set_ylabel('Amplitude'); ax.grid(True, alpha=0.3)
    
    fig.suptitle('Sawtooth Wave Fourier Series Approximation', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch00_fourier_series_sawtooth.png')

def plot_frequency_spectrum():
    """傅里叶级数 → 频谱：从时域波形到频域谱线"""
    T = 1.0
    t = np.linspace(0, 2*T, 1000)
    # 混合信号：基频 + 三次谐波 + 五次谐波
    f0 = 1.0 / T
    x = 1.0*np.sin(2*np.pi*f0*t) + 0.5*np.sin(2*np.pi*3*f0*t) + 0.3*np.sin(2*np.pi*5*f0*t)
    
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    
    # 左：时域波形
    axes[0].plot(t, x, 'b-', linewidth=1.5)
    axes[0].set_title('Time Domain: x(t) = sin(2πt) + 0.5·sin(6πt) + 0.3·sin(10πt)')
    axes[0].set_xlabel('t (s)'); axes[0].set_ylabel('x(t)')
    axes[0].grid(True, alpha=0.3)
    
    # 右：频谱
    freqs = [1, 3, 5]
    amps = [1.0, 0.5, 0.3]
    axes[1].stem(freqs, amps, basefmt='k-', linefmt='r-', markerfmt='ro')
    axes[1].set_xlim(0, 7)
    axes[1].set_ylim(0, 1.3)
    axes[1].set_title('Frequency Domain: Line Spectrum')
    axes[1].set_xlabel('Frequency (Hz)'); axes[1].set_ylabel('|Coefficient|')
    axes[1].grid(True, alpha=0.3)
    for f, a in zip(freqs, amps):
        axes[1].annotate(f'{a}', (f, a), textcoords="offset points", xytext=(0, 8), ha='center')
    
    fig.suptitle('Fourier Series: Time Domain ↔ Frequency Domain', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch00_freq_spectrum.png')

def plot_ctft_examples():
    """连续时间傅里叶变换示例"""
    fig, axes = plt.subplots(2, 2, figsize=(13, 8))
    
    # 1. 矩形脉冲 → sinc
    tau = 0.5
    t = np.linspace(-3, 3, 1000)
    rect = np.where(np.abs(t) <= tau/2, 1.0, 0.0)
    
    omega = np.linspace(-20, 20, 500)
    X_rect = tau * np.sinc(omega * tau / (2*np.pi))
    
    axes[0, 0].plot(t, rect, 'b-', linewidth=1.5)
    axes[0, 0].fill_between(t, 0, rect, alpha=0.2)
    axes[0, 0].set_title('Rectangular Pulse: rect(t/τ)')
    axes[0, 0].set_xlabel('t'); axes[0, 0].set_ylabel('x(t)'); axes[0, 0].grid(True, alpha=0.3)
    
    axes[0, 1].plot(omega, X_rect, 'r-', linewidth=1.5)
    axes[0, 1].set_title('CTFT: τ·sinc(ωτ/2π)')
    axes[0, 1].set_xlabel('ω'); axes[0, 1].set_ylabel('X(jω)'); axes[0, 1].grid(True, alpha=0.3)
    
    # 2. 指数衰减 → 有理函数
    a = 1.0
    t2 = np.linspace(0, 5, 500)
    exp_decay = np.exp(-a * t2)
    
    omega2 = np.linspace(-10, 10, 500)
    X_exp = 1.0 / (a + 1j*omega2)
    
    axes[1, 0].plot(t2, exp_decay, 'b-', linewidth=1.5)
    axes[1, 0].set_title('Exponential Decay: e^{-at}·u(t), a>0')
    axes[1, 0].set_xlabel('t'); axes[1, 0].set_ylabel('x(t)'); axes[1, 0].grid(True, alpha=0.3)
    
    axes[1, 1].plot(omega2, np.abs(X_exp), 'r-', linewidth=1.5)
    axes[1, 1].set_title('CTFT: |1/(a+jω)|')
    axes[1, 1].set_xlabel('ω'); axes[1, 1].set_ylabel('|X(jω)|'); axes[1, 1].grid(True, alpha=0.3)
    
    fig.suptitle('Continuous-Time Fourier Transform (CTFT) Pairs', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch00_ctft_pairs.png')

def plot_linear_algebra():
    """线性代数核心概念可视化"""
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # 1. 向量运算
    v1 = np.array([3, 1])
    v2 = np.array([1, 2])
    v_sum = v1 + v2
    v_diff = v1 - v2
    
    ax = axes[0]
    ax.arrow(0, 0, v1[0], v1[1], head_width=0.12, head_length=0.12, fc='b', ec='b', linewidth=2, label='v₁')
    ax.arrow(0, 0, v2[0], v2[1], head_width=0.12, head_length=0.12, fc='r', ec='r', linewidth=2, label='v₂')
    ax.arrow(0, 0, v_sum[0], v_sum[1], head_width=0.12, head_length=0.12, fc='purple', ec='purple', linewidth=2, label='v₁+v₂')
    ax.axhline(y=0, color='k', linewidth=0.3); ax.axvline(x=0, color='k', linewidth=0.3)
    ax.set_xlim(-1, 5); ax.set_ylim(-1, 4.5)
    ax.set_aspect('equal'); ax.set_xlabel('x'); ax.set_ylabel('y')
    ax.set_title('Vector Addition'); ax.legend(); ax.grid(True, alpha=0.2)
    
    # 2. 基向量与坐标系
    ax = axes[1]
    e1 = np.array([1, 0])
    e2 = np.array([0, 1])
    # 原坐标系
    ax.arrow(0, 0, e1[0], e1[1], head_width=0.08, head_length=0.08, fc='gray', ec='gray',
            linewidth=1.5, linestyle='--', alpha=0.6, label='e₁, e₂ (standard basis)')
    ax.arrow(0, 0, e2[0], e2[1], head_width=0.08, head_length=0.08, fc='gray', ec='gray',
            linewidth=1.5, linestyle='--', alpha=0.6)
    # 新基
    b1 = np.array([2, 0.5])
    b2 = np.array([0.5, 1.5])
    ax.arrow(0, 0, b1[0], b1[1], head_width=0.1, head_length=0.1, fc='b', ec='b', linewidth=2, label='b₁')
    ax.arrow(0, 0, b2[0], b2[1], head_width=0.1, head_length=0.1, fc='r', ec='r', linewidth=2, label='b₂')
    # 向量在新基下的坐标
    pt = np.array([2.5, 2.0])
    ax.plot(pt[0], pt[1], 'go', markersize=8, label='Point (2.5, 2.0)')
    ax.axhline(y=0, color='k', linewidth=0.3); ax.axvline(x=0, color='k', linewidth=0.3)
    ax.set_xlim(-0.5, 4); ax.set_ylim(-0.5, 3)
    ax.set_aspect('equal'); ax.set_xlabel('x'); ax.set_ylabel('y')
    ax.set_title('Change of Basis'); ax.legend(fontsize=8); ax.grid(True, alpha=0.2)
    
    # 3. 特征向量与变换
    ax = axes[2]
    # 矩阵 A = [[1.5, 0.5], [0.5, 1.5]] 作用于单位圆
    theta = np.linspace(0, 2*np.pi, 100)
    circle = np.vstack([np.cos(theta), np.sin(theta)])
    A = np.array([[1.5, 0.5], [0.5, 1.5]])
    ellipse = A @ circle
    
    ax.plot(circle[0], circle[1], 'gray', linewidth=1.5, alpha=0.5, label='Unit circle')
    ax.plot(ellipse[0], ellipse[1], 'b-', linewidth=2, label='A·(unit circle)')
    
    # 特征向量
    eigvals, eigvecs = np.linalg.eig(A)
    for i in range(2):
        v = eigvecs[:, i] * eigvals[i].real
        ax.arrow(0, 0, v[0], v[1], head_width=0.15, head_length=0.15,
                fc='r' if i==0 else 'g', ec='r' if i==0 else 'g', linewidth=2.5,
                label=f'λ={eigvals[i].real:.1f} eigenvector')
    
    ax.axhline(y=0, color='k', linewidth=0.3); ax.axvline(x=0, color='k', linewidth=0.3)
    ax.set_xlim(-2.5, 2.5); ax.set_ylim(-2.5, 2.5)
    ax.set_aspect('equal'); ax.set_xlabel('x'); ax.set_ylabel('y')
    ax.set_title('Eigenvalues & Eigenvectors'); ax.legend(fontsize=7); ax.grid(True, alpha=0.2)
    
    fig.suptitle('Linear Algebra: Key Concepts', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch00_linear_algebra.png')

def plot_inner_product():
    """内积与正交性"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # 左：内积几何意义
    ax = axes[0]
    v1 = np.array([3, 0.5])
    v2 = np.array([1.2, 2.5])
    proj = np.dot(v1, v2) / np.dot(v2, v2) * v2
    
    ax.arrow(0, 0, v1[0], v1[1], head_width=0.12, head_length=0.12, fc='b', ec='b', linewidth=2, label='v₁')
    ax.arrow(0, 0, v2[0], v2[1], head_width=0.12, head_length=0.12, fc='r', ec='r', linewidth=2, label='v₂')
    ax.arrow(0, 0, proj[0], proj[1], head_width=0.08, head_length=0.08, fc='green', ec='green',
            linewidth=1.5, linestyle='--', label=f'proj(v₁→v₂)')
    ax.plot([v1[0], proj[0]], [v1[1], proj[1]], 'k:', linewidth=0.8)
    
    dot = np.dot(v1, v2)
    ax.text(0.5, 3.2, f'⟨v₁,v₂⟩ = {dot:.2f}', fontsize=11,
            bbox=dict(boxstyle='round', fc='lightyellow', alpha=0.8))
    ax.axhline(y=0, color='k', linewidth=0.3); ax.axvline(x=0, color='k', linewidth=0.3)
    ax.set_xlim(-0.5, 4.5); ax.set_ylim(-0.5, 3.5)
    ax.set_aspect('equal'); ax.legend(fontsize=9); ax.grid(True, alpha=0.2)
    ax.set_title('Inner Product = Projection × Length')
    
    # 右：正交基
    ax = axes[1]
    # 正交的傅里叶基向量示意（离散化）
    N = 32
    basis1 = np.cos(2*np.pi*2*np.arange(N)/N)
    basis2 = np.cos(2*np.pi*3*np.arange(N)/N)
    
    ax.stem(np.arange(N), basis1, linefmt='b-', markerfmt='b.', basefmt='k-', label='cos(2π·2n/N)')
    ax.stem(np.arange(N), basis2, linefmt='r--', markerfmt='r.', basefmt='k-', label='cos(2π·3n/N)')
    ax.set_title(f'Orthogonal Fourier Basis\n⟨b₁,b₂⟩ = {np.dot(basis1,basis2):.1e} ≈ 0')
    ax.set_xlabel('n'); ax.legend(fontsize=8); ax.set_ylim(-1.2, 1.2); ax.grid(True, alpha=0.3)
    
    fig.suptitle('Inner Product & Orthogonality — Foundation of Fourier Analysis', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch00_inner_product.png')

def plot_convolution_continuous():
    """连续卷积的图解"""
    tau = np.linspace(-3, 6, 500)
    # 矩形信号
    x = np.where((tau >= 0) & (tau <= 2), 1.0, 0.0)
    # 指数衰减
    h = np.where(tau >= 0, np.exp(-tau), 0.0)
    # 卷积结果
    y = np.zeros_like(tau)
    dt = tau[1] - tau[0]
    for i, t_val in enumerate(tau):
        idx = int(max(0, min(len(tau)-1, (t_val)/dt)))
        if idx < len(x):
            y[i] = dt * np.sum(x[:idx+1][::-1] * h[:idx+1]) if idx < len(x) else 0
    # 简单近似
    y = np.convolve(x, h, mode='same') * dt
    
    fig, axes = plt.subplots(3, 1, figsize=(11, 7))
    
    axes[0].plot(tau, x, 'b-', linewidth=1.5)
    axes[0].fill_between(tau, 0, x, alpha=0.2)
    axes[0].set_title('x(t) = rect(t) - Input Signal')
    axes[0].set_ylabel('x(t)'); axes[0].grid(True, alpha=0.3)
    
    axes[1].plot(tau, h, 'r-', linewidth=1.5)
    axes[1].fill_between(tau, 0, h, alpha=0.2, color='red')
    axes[1].set_title('h(t) = e^{-t}·u(t) - System Impulse Response')
    axes[1].set_ylabel('h(t)'); axes[1].grid(True, alpha=0.3)
    
    axes[2].plot(tau, y, 'purple', linewidth=1.5)
    axes[2].fill_between(tau, 0, y, alpha=0.2, color='purple')
    axes[2].set_title('y(t) = x(t) * h(t) - Convolution Output')
    axes[2].set_xlabel('t'); axes[2].set_ylabel('y(t)'); axes[2].grid(True, alpha=0.3)
    
    fig.suptitle('Continuous-Time Convolution: y(t) = ∫ x(τ)·h(t-τ) dτ', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch00_convolution_continuous.png')


if __name__ == '__main__':
    plot_euler_formula()
    plot_fourier_series_square()
    plot_fourier_series_sawtooth()
    plot_frequency_spectrum()
    plot_ctft_examples()
    plot_linear_algebra()
    plot_inner_product()
    plot_convolution_continuous()
    print("Ch00 prerequisite images generated successfully!")
