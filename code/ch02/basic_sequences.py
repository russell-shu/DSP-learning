"""
第2章：时域中的离散时间信号和系统 - 基本序列可视化
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.size'] = 12

OUTPUT_DIR = '../../images'

def save(fig, name):
    fig.savefig(f'{OUTPUT_DIR}/{name}', dpi=150, bbox_inches='tight')
    plt.close(fig)

def plot_unit_sample():
    """2.1.2 单位抽样序列 δ[n]"""
    n = np.arange(-10, 21)
    delta = np.where(n == 0, 1, 0)
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.stem(n, delta, basefmt='k-')
    ax.set_xlabel('n'); ax.set_ylabel('δ[n]')
    ax.set_title('Unit Sample Sequence δ[n]')
    ax.set_ylim(-0.1, 1.3); ax.grid(True, alpha=0.3)
    save(fig, 'ch02_unit_sample.png')

def plot_unit_step():
    """2.1.2 单位阶跃序列 μ[n]"""
    n = np.arange(-10, 21)
    u = np.where(n >= 0, 1, 0)
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.stem(n, u, basefmt='k-')
    ax.set_xlabel('n'); ax.set_ylabel('μ[n]')
    ax.set_title('Unit Step Sequence μ[n]')
    ax.set_ylim(-0.1, 1.3); ax.grid(True, alpha=0.3)
    save(fig, 'ch02_unit_step.png')

def plot_exponential():
    """2.1.2 因果指数衰减序列"""
    fig, axes = plt.subplots(2, 2, figsize=(10, 6))
    alphas = [0.5, 0.8, -0.7, 1.1]
    n = np.arange(0, 30)
    for ax, alpha in zip(axes.flat, alphas):
        x = alpha**n
        ax.stem(n, x, basefmt='k-')
        ax.set_title(f'α={alpha}' + (' (发散)' if abs(alpha)>1 else ' (收敛)'))
        ax.set_xlabel('n'); ax.set_ylabel('x[n]'); ax.grid(True, alpha=0.3)
    fig.suptitle('Causal Exponential Sequences x[n]=α^n·μ[n]')
    fig.tight_layout()
    save(fig, 'ch02_exponential.png')

def plot_sinusoid():
    """2.1.2 正弦序列"""
    fig, axes = plt.subplots(2, 2, figsize=(10, 6))
    omegas = [np.pi/8, np.pi/4, np.pi/2, np.pi]
    n = np.arange(0, 40)
    for ax, omega in zip(axes.flat, omegas):
        x = np.cos(omega * n)
        ax.plot(n, x, 'b-o', markersize=3)
        ax.set_title(f'cos({omega/ np.pi:.2f}π·n)')
        ax.set_xlabel('n'); ax.set_ylabel('x[n]')
        ax.set_ylim(-1.2, 1.2); ax.grid(True, alpha=0.3)
    fig.suptitle('Sinusoidal Sequences at Different Frequencies')
    fig.tight_layout()
    save(fig, 'ch02_sinusoid.png')

def plot_aliasing():
    """2.1.2 混叠现象演示"""
    n = np.arange(0, 20)
    omega1 = np.pi / 8
    omega2 = omega1 + 2 * np.pi
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.stem(n, np.cos(omega1 * n), linefmt='b-', markerfmt='bo',
            label=f'ω={omega1/np.pi:.2f}π', basefmt='k-')
    ax.stem(n, np.cos(omega2 * n), linefmt='r--', markerfmt='rs',
            label=f'ω={omega2/np.pi:.2f}π (alias)', basefmt='k-')
    ax.legend(); ax.set_xlabel('n'); ax.set_ylabel('x[n]')
    ax.set_title('Aliasing: cos(ω·n) = cos((ω+2π)·n)')
    ax.grid(True, alpha=0.3)
    save(fig, 'ch02_aliasing.png')

def plot_window():
    """2.1.2 矩形窗序列"""
    n = np.arange(-5, 16)
    N1, N2 = 2, 10
    w = np.where((n >= N1) & (n <= N2), 1, 0)
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.stem(n, w, basefmt='k-')
    ax.axvspan(N1 - 0.5, N2 + 0.5, alpha=0.15, color='orange')
    ax.set_xlabel('n'); ax.set_ylabel('w[n]')
    ax.set_title(f'Rectangular Window w[n], N1={N1}, N2={N2}')
    ax.set_ylim(-0.1, 1.3); ax.grid(True, alpha=0.3)
    save(fig, 'ch02_rect_window.png')

def plot_signal_ops():
    """2.1.4 信号基本运算：位移、反褶、尺度变换"""
    n = np.arange(-10, 21)
    x_orig = np.where((n >= -2) & (n <= 5), (n + 2) * 0.5, 0)
    x_orig = np.where((n >= 5) & (n <= 10), -(n - 10) * 0.4, x_orig)
    
    fig, axes = plt.subplots(2, 2, figsize=(11, 6))
    op_names = [('Original x[n]', 0, 0), ('Shift x[n-3]', 3, 0),
                ('Reverse x[-n]', 0, 1), ('Downsample x[2n]', 0, 1)]
    for ax, (title, shift, op_idx) in zip(axes.flat, op_names):
        if op_idx == 0:  # shift
            nn = n + shift if shift != 0 else n
            y = x_orig
        elif op_idx == 1:  # reverse or downsample
            if 'Reverse' in title:
                nn = -n; y = x_orig
            else:
                nn = n[::2]; y = x_orig[::2]
        # handle reverse
        if title == 'Reverse x[-n]':
            ax.stem(n, np.interp(n, -n, x_orig, left=0, right=0), basefmt='k-')
        elif title == 'Downsample x[2n]':
            ax.stem(nn, y, basefmt='k-')
        elif title == 'Original x[n]':
            ax.stem(n, x_orig, basefmt='k-')
        else:
            ax.stem(nn, y, basefmt='k-')
        ax.set_title(title); ax.set_xlabel('n'); ax.grid(True, alpha=0.3)
    fig.suptitle('Basic Signal Operations')
    fig.tight_layout()
    save(fig, 'ch02_signal_ops.png')

def plot_convolution():
    """2.1.5 卷积运算演示"""
    x = np.array([1, 2, 1, 0.5])
    h = np.array([1, 0.5, 0.25])
    y = np.convolve(x, h)
    
    fig, axes = plt.subplots(3, 1, figsize=(10, 6))
    
    n_x = np.arange(len(x))
    n_h = np.arange(len(h))
    n_y = np.arange(len(y))
    
    axes[0].stem(n_x, x, basefmt='k-')
    axes[0].set_title('x[n] (Input)'); axes[0].grid(True, alpha=0.3)
    
    axes[1].stem(n_h, h, basefmt='k-')
    axes[1].set_title('h[n] (Impulse Response)'); axes[1].grid(True, alpha=0.3)
    
    axes[2].stem(n_y, y, basefmt='k-')
    axes[2].set_title('y[n] = x[n] * h[n] (Output)'); axes[2].grid(True, alpha=0.3)
    
    for ax in axes: ax.set_xlabel('n'); ax.set_ylabel('Amplitude')
    fig.tight_layout()
    save(fig, 'ch02_convolution.png')

def plot_symmetry_decomposition():
    """2.1.3 信号对称分解：偶部分 + 奇部分"""
    n = np.arange(-8, 9)
    x = np.array([0, 0, 0.2, 0.5, 1.0, 1.5, 1.0, 0.5, 0.3,
                  0.8, 1.2, 0.7, 0.3, 0.1, 0, 0, 0])
    x_even = 0.5 * (x + x[::-1])
    x_odd = 0.5 * (x - x[::-1])
    
    fig, axes = plt.subplots(3, 1, figsize=(10, 7))
    axes[0].stem(n, x, basefmt='k-')
    axes[0].set_title('x[n] (Original)'); axes[0].grid(True, alpha=0.3)
    axes[1].stem(n, x_even, basefmt='k-')
    axes[1].set_title('x_e[n] = (x[n]+x[-n])/2 (Even Part)'); axes[1].grid(True, alpha=0.3)
    axes[2].stem(n, x_odd, basefmt='k-')
    axes[2].set_title('x_o[n] = (x[n]-x[-n])/2 (Odd Part)'); axes[2].grid(True, alpha=0.3)
    for ax in axes: ax.set_xlabel('n'); ax.set_ylabel('Amplitude')
    fig.tight_layout()
    save(fig, 'ch02_symmetry.png')

def plot_correlation():
    """2.1.5 互相关与自相关"""
    x = np.array([1, 0.5, 0.25, 0.125])
    y = np.array([0, 0.5, 0.25, 0.125, 1])
    corr = np.correlate(x, y, mode='full')
    auto_corr = np.correlate(x, x, mode='full')
    
    fig, axes = plt.subplots(2, 1, figsize=(10, 6))
    lags = np.arange(-len(y)+1, len(x))
    axes[0].stem(lags, corr, basefmt='k-')
    axes[0].set_title('Cross-correlation r_{xy}[l]'); axes[0].grid(True, alpha=0.3)
    
    lags_auto = np.arange(-len(x)+1, len(x))
    axes[1].stem(lags_auto, auto_corr, basefmt='k-')
    axes[1].set_title('Auto-correlation r_{xx}[l]'); axes[1].grid(True, alpha=0.3)
    for ax in axes: ax.set_xlabel('Lag l'); ax.set_ylabel('Value')
    fig.tight_layout()
    save(fig, 'ch02_correlation.png')


if __name__ == '__main__':
    plot_unit_sample()
    plot_unit_step()
    plot_exponential()
    plot_sinusoid()
    plot_aliasing()
    plot_window()
    plot_signal_ops()
    plot_convolution()
    plot_symmetry_decomposition()
    plot_correlation()
    print("Ch02 images generated successfully!")
