"""
第3章：离散时间傅里叶变换 (DTFT) - 演示与可视化
"""
import numpy as np
import matplotlib.pyplot as plt

OUTPUT_DIR = '../../images'

def save(fig, name):
    fig.savefig(f'{OUTPUT_DIR}/{name}', dpi=150, bbox_inches='tight')
    plt.close(fig)

def compute_dtft(x, n, omega):
    """计算序列 x 在频率 omega 上的 DTFT"""
    X = np.zeros(len(omega), dtype=complex)
    for k, w in enumerate(omega):
        X[k] = np.sum(x * np.exp(-1j * w * n))
    return X

def plot_dtft_exponential():
    """3.1.3 因果实指数序列的DTFT：x[n]=α^n μ[n], |α|<1"""
    alpha = 0.8
    n = np.arange(0, 50)
    x = alpha ** n
    
    omega = np.linspace(-2*np.pi, 2*np.pi, 800)
    X = compute_dtft(x, n, omega)
    
    fig, axes = plt.subplots(3, 1, figsize=(11, 8))
    
    # 时域
    axes[0].stem(n[:30], x[:30], basefmt='k-')
    axes[0].set_title(f'Time Domain: x[n] = {alpha}ⁿ μ[n]')
    axes[0].set_xlabel('n'); axes[0].set_ylabel('x[n]'); axes[0].grid(True, alpha=0.3)
    
    # 幅度谱
    axes[1].plot(omega/np.pi, np.abs(X), 'b')
    axes[1].set_title('Magnitude Spectrum |X(e^{jω})|')
    axes[1].set_xlabel('ω/π'); axes[1].set_ylabel('|X(e^{jω})|')
    axes[1].grid(True, alpha=0.3)
    axes[1].axvline(x=1, color='r', linestyle='--', alpha=0.3, label='π')
    axes[1].axvline(x=-1, color='r', linestyle='--', alpha=0.3)
    axes[1].legend()
    
    # 相位谱
    axes[2].plot(omega/np.pi, np.angle(X), 'r')
    axes[2].set_title('Phase Spectrum ∠X(e^{jω})')
    axes[2].set_xlabel('ω/π'); axes[2].set_ylabel('Phase (rad)')
    axes[2].grid(True, alpha=0.3)
    
    fig.tight_layout()
    save(fig, 'ch03_dtft_exponential.png')

def plot_dtft_sinc():
    """3.2.2 Sinc序列及其理想低通DTFT"""
    omega_c = np.pi / 2
    n = np.arange(-40, 41)
    # sinc sequence: sin(ωc·n) / (π·n)
    h = np.where(n == 0, omega_c / np.pi, np.sin(omega_c * n) / (np.pi * n))
    
    omega = np.linspace(-np.pi, np.pi, 600)
    H = np.zeros(len(omega), dtype=complex)
    H[np.abs(omega) <= omega_c] = 1.0
    
    fig, axes = plt.subplots(2, 1, figsize=(10, 6))
    axes[0].stem(n, h, basefmt='k-')
    axes[0].set_title(f'Ideal Lowpass: h[n]=sin(ωc·n)/(π·n), ωc={omega_c/np.pi:.1f}π')
    axes[0].set_xlabel('n'); axes[0].set_ylabel('h[n]'); axes[0].grid(True, alpha=0.3)
    
    axes[1].plot(omega/np.pi, np.abs(H), 'b', linewidth=2)
    axes[1].fill_between(omega/np.pi, 0, np.abs(H),
                         where=(np.abs(omega) <= omega_c), alpha=0.3)
    axes[1].set_title('DTFT: Ideal Lowpass Filter (Magnitude)')
    axes[1].set_xlabel('ω/π'); axes[1].set_ylabel('|H(e^{jω})|')
    axes[1].set_ylim(-0.1, 1.3); axes[1].grid(True, alpha=0.3)
    
    fig.tight_layout()
    save(fig, 'ch03_dtft_sinc.png')

def plot_dtft_pairs():
    """3.4 典型序列的DTFT变换对"""
    fig, axes = plt.subplots(3, 3, figsize=(14, 10))
    omega = np.linspace(-2*np.pi, 2*np.pi, 500)
    
    pairs = [
        ('δ[n]', lambda w: np.ones_like(w), 'Magnitude', 1),
        ('αⁿ μ[n], α=0.8', lambda w: np.abs(1/(1-0.8*np.exp(-1j*w))), 'Magnitude', 0.8),
        ('cos(ω₀n), ω₀=π/4', lambda w: np.abs(np.pi*(np.isclose(np.mod(w, 2*np.pi), np.pi/4, atol=0.02).astype(float) + 
                                                        np.isclose(np.mod(w, 2*np.pi), 2*np.pi-np.pi/4, atol=0.02).astype(float))), 'Magnitude', 0),
    ]
    
    for idx, (title, fn, ylabel, _) in enumerate(pairs):
        ax = axes[0, idx]
        vals = fn(omega)
        ax.plot(omega/np.pi, vals)
        ax.set_title(title); ax.set_xlabel('ω/π')
        ax.grid(True, alpha=0.3)
    
    fig.suptitle('Common DTFT Transform Pairs')
    fig.tight_layout()
    save(fig, 'ch03_dtft_pairs.png')

def plot_sampling_theorem():
    """3.5 采样定理演示：正常采样 vs 欠采样"""
    T = 0.01
    t = np.arange(-2, 2, T)
    f_sig = 5.0  # 原始信号频率 5 Hz
    x_orig = np.cos(2 * np.pi * f_sig * t)
    
    fig, axes = plt.subplots(3, 1, figsize=(12, 8))
    
    # 原始连续信号
    axes[0].plot(t, x_orig, 'b-', alpha=0.7)
    axes[0].set_title(f'Original Continuous Signal: cos(2π·{f_sig}·t) Hz')
    axes[0].set_xlabel('t (s)'); axes[0].set_ylabel('Amplitude'); axes[0].grid(True, alpha=0.3)
    
    # 充分采样 (fs=20Hz > 2*fmax=10Hz)
    fs_ok = 20
    Ts_ok = 1/fs_ok
    n_ok = np.arange(t[0]/Ts_ok, t[-1]/Ts_ok + 1, dtype=int)
    t_ok = n_ok * Ts_ok
    x_ok = np.cos(2 * np.pi * f_sig * t_ok)
    axes[1].stem(t_ok, x_ok, basefmt='k-')
    axes[1].plot(t, x_orig, 'b-', alpha=0.2)
    axes[1].set_title(f'Proper Sampling: fs={fs_ok} Hz > 2·{f_sig} Hz (Nyquist ✓)')
    axes[1].set_xlabel('t (s)'); axes[1].set_ylabel('Amplitude'); axes[1].grid(True, alpha=0.3)
    
    # 欠采样 (fs=6Hz < 2*fmax=10Hz)
    fs_bad = 6
    Ts_bad = 1/fs_bad
    n_bad = np.arange(t[0]/Ts_bad, t[-1]/Ts_bad + 1, dtype=int)
    t_bad = n_bad * Ts_bad
    x_bad = np.cos(2 * np.pi * f_sig * t_bad)
    axes[2].stem(t_bad, x_bad, basefmt='k-')
    axes[2].plot(t, x_orig, 'b-', alpha=0.2)
    axes[2].set_title(f'Undersampling (Aliasing!): fs={fs_bad} Hz < 2·{f_sig} Hz')
    axes[2].set_xlabel('t (s)'); axes[2].set_ylabel('Amplitude'); axes[2].grid(True, alpha=0.3)
    
    fig.tight_layout()
    save(fig, 'ch03_sampling_theorem.png')

def plot_frequency_domain_sampling():
    """3.5.2 频谱周期延拓 - 采样引起频域周期性"""
    # 模拟带限信号频谱（三角形）
    omega = np.linspace(-np.pi*4, np.pi*4, 1000)
    # 原始频谱：限制在 [-B, B] 内
    B = np.pi * 0.3
    X_orig = np.maximum(1 - np.abs(omega) / B, 0)
    
    # 以采样频率 ws 延拓
    ws = np.pi * 1.5  # 采样频率
    
    fig, axes = plt.subplots(3, 1, figsize=(11, 8))
    
    axes[0].plot(omega/np.pi, X_orig, 'b', linewidth=2)
    axes[0].fill_between(omega/np.pi, 0, X_orig, alpha=0.3)
    axes[0].set_title('Original Bandlimited Spectrum (Baseband)')
    axes[0].set_xlabel('Ω/π'); axes[0].set_ylabel('|X(jΩ)|'); axes[0].grid(True, alpha=0.3)
    
    # 周期延拓 - 正常采样
    X_periodic = np.zeros_like(omega)
    for k in range(-3, 4):
        X_periodic += np.maximum(1 - np.abs(omega - k*ws) / B, 0)
    axes[1].plot(omega/np.pi, X_periodic, 'r', linewidth=1.5)
    axes[1].fill_between(omega/np.pi, 0, X_periodic, alpha=0.2, color='red')
    axes[1].axvline(x=ws/np.pi, color='g', linestyle='--', alpha=0.5, label=f'ws={ws/np.pi:.1f}π')
    axes[1].axvline(x=-ws/np.pi, color='g', linestyle='--', alpha=0.5)
    axes[1].set_title('After Sampling: Periodic Spectrum (ws > 2B, No Aliasing)')
    axes[1].set_xlabel('Ω/π'); axes[1].set_ylabel('|X_p(jΩ)|'); axes[1].grid(True, alpha=0.3)
    axes[1].legend()
    
    # 欠采样：混叠
    ws_bad = np.pi * 0.4
    X_alias = np.zeros_like(omega)
    for k in range(-4, 5):
        X_alias += np.maximum(1 - np.abs(omega - k*ws_bad) / B, 0)
    axes[2].plot(omega/np.pi, X_alias, 'm', linewidth=1.5)
    axes[2].fill_between(omega/np.pi, 0, X_alias, alpha=0.2, color='magenta')
    axes[2].set_title(f'Undersampling: Aliasing (ws={ws_bad/np.pi:.2f}π < 2B)')
    axes[2].set_xlabel('Ω/π'); axes[2].set_ylabel('|X_p(jΩ)|'); axes[2].grid(True, alpha=0.3)
    
    fig.tight_layout()
    save(fig, 'ch03_freq_domain_sampling.png')

def plot_reconstruction():
    """3.5.3 Sinc插值重建"""
    T = 1.0
    n_samples = np.arange(-5, 6)
    x_samples = np.array([0, 0.3, 0.7, 1.0, 0.7, 0.3, 0, -0.3, -0.7, -1.0, -0.5])
    
    t_dense = np.linspace(-5, 5, 500)
    x_reconstructed = np.zeros_like(t_dense)
    for i, (n, val) in enumerate(zip(n_samples, x_samples)):
        x_reconstructed += val * np.sinc((t_dense - n * T) / T)
    
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(t_dense, x_reconstructed, 'b-', linewidth=1.5, label='Reconstructed')
    ax.stem(n_samples, x_samples, linefmt='r-', markerfmt='ro', basefmt='k-', label='Samples')
    ax.set_title('Signal Reconstruction via Sinc Interpolation')
    ax.set_xlabel('t'); ax.set_ylabel('Amplitude')
    ax.legend(); ax.grid(True, alpha=0.3)
    save(fig, 'ch03_reconstruction.png')

def plot_vuvuzela_filter():
    """3.1.1 呜呜祖拉噪声滤除原理"""
    omega = np.linspace(0, np.pi, 500)
    # 模拟：人声 50-500Hz，噪声集中在高频
    f_voice = np.exp(-((omega - 0.15*np.pi)**2) / (0.005))
    f_noise = 0.3 * np.exp(-((omega - 0.7*np.pi)**2) / (0.002))
    f_total = f_voice + f_noise
    # 理想低通滤波器
    cutoff = 0.4 * np.pi
    filt = np.where(omega <= cutoff, 1.0, 0.0)
    f_filtered = f_total * filt
    
    fig, axes = plt.subplots(3, 1, figsize=(10, 7))
    axes[0].plot(omega/np.pi, f_total, 'b')
    axes[0].set_title('Spectrum Before Filtering (Voice + Vuvuzela Noise)')
    axes[0].set_ylabel('|X(e^{jω})|'); axes[0].grid(True, alpha=0.3)
    
    axes[1].plot(omega/np.pi, filt, 'g', linewidth=2)
    axes[1].fill_between(omega/np.pi, 0, filt, alpha=0.2, color='green')
    axes[1].set_title(f'Lowpass Filter (Cutoff = {cutoff/np.pi:.1f}π)')
    axes[1].set_ylabel('|H(e^{jω})|'); axes[1].grid(True, alpha=0.3)
    
    axes[2].plot(omega/np.pi, f_filtered, 'r')
    axes[2].set_title('Spectrum After Filtering (Clean Voice)')
    axes[2].set_xlabel('ω/π'); axes[2].set_ylabel('|Y(e^{jω})|'); axes[2].grid(True, alpha=0.3)
    
    fig.tight_layout()
    save(fig, 'ch03_vuvuzela.png')

if __name__ == '__main__':
    plot_dtft_exponential()
    plot_dtft_sinc()
    plot_dtft_pairs()
    plot_sampling_theorem()
    plot_frequency_domain_sampling()
    plot_reconstruction()
    plot_vuvuzela_filter()
    print("Ch03 images generated successfully!")
