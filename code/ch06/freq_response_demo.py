"""
第6章：变换域中的离散时间系统 - 频率响应
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import freqz, tf2zpk

OUTPUT_DIR = '../../images'

def save(fig, name):
    fig.savefig(f'{OUTPUT_DIR}/{name}', dpi=150, bbox_inches='tight')
    plt.close(fig)

def plot_frequency_response():
    """6.1 系统频率响应：幅度与相位"""
    # 二阶系统：H(z) = (1 + z^{-1}) / (1 - 1.5z^{-1} + 0.7z^{-2})
    b = [1, 1, 0]
    a = [1, -1.5, 0.7]
    
    w, h = freqz(b, a, worN=512)
    
    fig, axes = plt.subplots(3, 1, figsize=(10, 8))
    
    # 幅度响应
    axes[0].plot(w/np.pi, 20*np.log10(np.abs(h) + 1e-12), 'b')
    axes[0].set_title('Magnitude Response |H(e^{jω})| (dB)')
    axes[0].set_ylabel('dB'); axes[0].grid(True, alpha=0.3)
    
    # 相位响应
    axes[1].plot(w/np.pi, np.angle(h), 'r')
    axes[1].set_title('Phase Response ∠H(e^{jω})')
    axes[1].set_ylabel('Phase (rad)'); axes[1].grid(True, alpha=0.3)
    
    # 群延迟
    gd = -np.diff(np.unwrap(np.angle(h))) / (w[1] - w[0])
    axes[2].plot(w[:-1]/np.pi, gd, 'g')
    axes[2].set_title('Group Delay')
    axes[2].set_xlabel('ω/π'); axes[2].set_ylabel('Samples'); axes[2].grid(True, alpha=0.3)
    
    fig.tight_layout()
    save(fig, 'ch06_freq_response.png')

def plot_phase_types():
    """6.2 线性相位、零相位、全通系统"""
    fig, axes = plt.subplots(3, 1, figsize=(10, 8))
    
    # 线性相位 FIR
    M = 10
    n = np.arange(M + 1)
    h_lp = np.sinc(0.25 * (n - M/2)) * np.hamming(M + 1)
    w1, h1 = freqz(h_lp, 1, worN=256)
    
    axes[0].plot(w1/np.pi, np.unwrap(np.angle(h1)), 'b')
    axes[0].set_title('Linear-Phase FIR Filter (Phase = -ω·M/2)')
    axes[0].set_ylabel('Phase (rad)'); axes[0].grid(True, alpha=0.3)
    
    # 零相位
    # H(z) = H₁(z)·H₁(z⁻¹)
    b_zp = np.convolve(h_lp, h_lp[::-1])
    w2, h2 = freqz(b_zp, 1, worN=256)
    w2_delay = int(len(b_zp)//2)
    
    axes[1].plot(w2/np.pi, np.unwrap(np.angle(h2)), 'g')
    axes[1].set_title('Zero-Phase Filter (Phase ≈ 0)')
    axes[1].set_ylabel('Phase (rad)'); axes[1].grid(True, alpha=0.3)
    
    # 一阶全通
    a_ap = 0.7
    b_ap = [a_ap, -1]
    a_coeff = [1, -a_ap]
    w3, h3 = freqz(b_ap, a_coeff, worN=256)
    
    axes[2].plot(w3/np.pi, np.abs(h3), 'r')
    axes[2].set_title('All-Pass Filter: |H(e^{jω})| = 1')
    axes[2].set_xlabel('ω/π'); axes[2].set_ylabel('|H(e^{jω})|')
    axes[2].set_ylim(0.9, 1.1); axes[2].grid(True, alpha=0.3)
    
    fig.tight_layout()
    save(fig, 'ch06_phase_types.png')


if __name__ == '__main__':
    plot_frequency_response()
    plot_phase_types()
    print("Ch06 images generated successfully!")
