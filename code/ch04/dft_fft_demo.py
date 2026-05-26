"""
第4章：离散傅里叶变换 (DFT) 和 快速傅里叶变换 (FFT)
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftshift, ifft
import time

OUTPUT_DIR = '../../images'

def save(fig, name):
    fig.savefig(f'{OUTPUT_DIR}/{name}', dpi=150, bbox_inches='tight')
    plt.close(fig)

def plot_dtft_vs_dft():
    """4.1 DFT是DTFT的频域采样"""
    n = np.arange(0, 16)
    x = 0.8 ** n * np.cos(np.pi * n / 4)  # 衰减余弦
    
    # DTFT: 连续频率
    omega = np.linspace(0, 2*np.pi, 400)
    X_dtft = np.zeros(len(omega), dtype=complex)
    for k, w in enumerate(omega):
        X_dtft[k] = np.sum(x * np.exp(-1j * w * n))
    
    # DFT: N点采样
    N = 16
    X_dft = fft(x, N)
    omega_dft = 2 * np.pi * np.arange(N) / N
    
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(omega/np.pi, np.abs(X_dtft), 'b-', linewidth=1.5, label='DTFT (continuous)')
    ax.stem(omega_dft/np.pi, np.abs(X_dft), linefmt='r-', markerfmt='ro',
            basefmt='k-', label=f'DFT (N={N} samples)')
    ax.set_xlabel('ω/π'); ax.set_ylabel('|X(e^{jω})|')
    ax.set_title('DFT = Frequency-Domain Sampling of DTFT')
    ax.legend(); ax.grid(True, alpha=0.3)
    save(fig, 'ch04_dtft_vs_dft.png')

def plot_zero_padding():
    """4.1.4 时域补零：提高频域分辨率"""
    n = np.arange(0, 8)
    x = np.sin(np.pi * n / 3) * (0.9 ** n)
    
    fig, axes = plt.subplots(2, 2, figsize=(11, 7))
    N_vals = [8, 16, 32, 64]
    
    for ax, N in zip(axes.flat, N_vals):
        X = fft(x, N)
        X_shifted = fftshift(X)
        omega = 2 * np.pi * fftshift(np.arange(N) - N//2) / N
        ax.plot(omega/np.pi, np.abs(X_shifted), 'b-o', markersize=3)
        ax.set_title(f'N={N}-point DFT')
        ax.set_xlabel('ω/π'); ax.set_ylabel('|X[k]|'); ax.grid(True, alpha=0.3)
    
    fig.suptitle('Zero-Padding: Higher Frequency Resolution')
    fig.tight_layout()
    save(fig, 'ch04_zero_padding.png')

def plot_dft_properties():
    """4.2 DFT性质：线性、时移、卷积"""
    N = 16
    n = np.arange(N)
    x = np.sin(2 * np.pi * 3 * n / N)
    y = np.cos(2 * np.pi * 2 * n / N)
    
    X = fft(x)
    Y = fft(y)
    
    # 时移
    n0 = 3
    x_shifted = np.roll(x, n0)
    X_shifted = fft(x_shifted)
    
    # 卷积
    z = np.convolve(x, y)[:N]  # circular via linear approx
    Z = fft(z, N)
    
    fig, axes = plt.subplots(2, 3, figsize=(14, 7))
    
    axes[0, 0].stem(n, x, basefmt='k-')
    axes[0, 0].set_title('x[n] (Original)'); axes[0, 0].set_xlabel('n')
    
    axes[0, 1].stem(n, np.abs(X), basefmt='k-')
    axes[0, 1].set_title('|X[k]|'); axes[0, 1].set_xlabel('k')
    
    axes[0, 2].stem(n, np.angle(X), basefmt='k-')
    axes[0, 2].set_title('∠X[k]'); axes[0, 2].set_xlabel('k')
    
    axes[1, 0].stem(n, x_shifted, basefmt='k-')
    axes[1, 0].set_title(f'x[n-{n0}] (Shifted)'); axes[1, 0].set_xlabel('n')
    
    axes[1, 1].stem(n, np.abs(X_shifted), basefmt='k-')
    axes[1, 1].set_title('|X_shift[k]| = |X[k]|'); axes[1, 1].set_xlabel('k')
    
    axes[1, 2].stem(n, np.abs(Z), basefmt='k-')
    axes[1, 2].set_title('|X·Y| (Convolution Theorem)'); axes[1, 2].set_xlabel('k')
    
    fig.tight_layout()
    save(fig, 'ch04_dft_properties.png')

def plot_spectral_leakage():
    """4.3 频谱泄露"""
    N = 64
    n = np.arange(N)
    
    fig, axes = plt.subplots(2, 2, figsize=(11, 7))
    
    # 整周期采样：无泄露
    f_int = 8 / N  # exactly 8 cycles
    x_int = np.cos(2 * np.pi * 8 * n / N)
    X_int = np.abs(fft(x_int))
    
    axes[0, 0].stem(n, x_int, basefmt='k-')
    axes[0, 0].set_title(f'Integer Cycles: {N/8:.0f} periods'); axes[0, 0].set_xlabel('n')
    axes[0, 1].stem(np.arange(N//2), X_int[:N//2]/N*2, basefmt='k-')
    axes[0, 1].set_title('DFT: No Leakage'); axes[0, 1].set_xlabel('k')
    
    # 非整周期：泄露
    f_frac = 7.5 / N
    x_frac = np.cos(2 * np.pi * 7.5 * n / N)
    X_frac = np.abs(fft(x_frac))
    
    axes[1, 0].stem(n, x_frac, basefmt='k-')
    axes[1, 0].set_title('Fractional Cycles: 7.5 periods'); axes[1, 0].set_xlabel('n')
    axes[1, 1].stem(np.arange(N//2), X_frac[:N//2]/N*2, basefmt='k-')
    axes[1, 1].set_title('DFT: Spectral Leakage'); axes[1, 1].set_xlabel('k')
    
    fig.suptitle('Spectral Leakage: Integer vs Fractional Periods')
    fig.tight_layout()
    save(fig, 'ch04_spectral_leakage.png')

def plot_fft_speed():
    """4.4 FFT vs DFT 速度对比"""
    sizes = [64, 128, 256, 512, 1024]
    times_fft = []
    times_direct = []
    
    for N in sizes:
        x = np.random.randn(N)
        # FFT
        start = time.perf_counter()
        for _ in range(100):
            fft(x)
        times_fft.append((time.perf_counter() - start) / 100 * 1000)
        
        # Direct O(N^2)
        if N <= 256:
            W = np.exp(-2j * np.pi * np.outer(np.arange(N), np.arange(N)) / N)
            start = time.perf_counter()
            for _ in range(10):
                W @ x
            times_direct.append((time.perf_counter() - start) / 10 * 1000)
        else:
            times_direct.append(None)
    
    fig, ax = plt.subplots(figsize=(9, 5))
    valid_mask = [t is not None for t in times_direct]
    ax.plot([s for s, v in zip(sizes, valid_mask) if v],
            [t for t, v in zip(times_direct, valid_mask) if v],
            'r-o', label='Direct DFT O(N²)')
    ax.plot(sizes, times_fft, 'b-s', label='FFT O(N log N)')
    ax.set_xlabel('N'); ax.set_ylabel('Time (ms)')
    ax.set_title('FFT vs Direct DFT Computation Time')
    ax.legend(); ax.grid(True, alpha=0.3)
    ax.set_yscale('log')
    save(fig, 'ch04_fft_speed.png')


if __name__ == '__main__':
    plot_dtft_vs_dft()
    plot_zero_padding()
    plot_dft_properties()
    plot_spectral_leakage()
    plot_fft_speed()
    print("Ch04 images generated successfully!")
