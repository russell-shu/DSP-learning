"""
第7章：滤波器设计 - FIR & IIR
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, freqz, butter, cheby1, ellip, iirnotch

OUTPUT_DIR = '../../images'

def save(fig, name):
    fig.savefig(f'{OUTPUT_DIR}/{name}', dpi=150, bbox_inches='tight')
    plt.close(fig)

def plot_window_method():
    """7.1 窗函数法设计FIR滤波器"""
    fig, axes = plt.subplots(2, 2, figsize=(13, 8))
    N = 51
    n = np.arange(N)
    cutoff = 0.3  # normalized
    
    # 理想低通冲激响应
    h_ideal = cutoff * np.sinc(cutoff * (n - (N-1)/2))
    
    windows = {
        'Rectangular': np.ones(N),
        'Hamming': np.hamming(N),
        'Blackman': np.blackman(N),
        'Kaiser (β=5)': np.kaiser(N, 5),
    }
    
    for ax, (name, win) in zip(axes.flat, windows.items()):
        h = h_ideal * win
        w, H = freqz(h, 1, worN=512)
        ax.plot(w/np.pi, 20*np.log10(np.abs(H) + 1e-12), 'b', linewidth=1)
        ax.set_title(f'{name} Window')
        ax.set_xlabel('ω/π'); ax.set_ylabel('|H(e^{jω})| (dB)')
        ax.set_ylim(-80, 5); ax.grid(True, alpha=0.3)
        ax.axvline(x=cutoff, color='r', linestyle='--', alpha=0.5)
    
    fig.suptitle('FIR Lowpass Filter Design: Window Method', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch07_window_method.png')

def plot_fir_vs_iir():
    """7.2 FIR vs IIR 比较"""
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    
    # FIR: 凯撒窗
    N_fir = 51
    h_fir = firwin(N_fir, 0.3, window=('kaiser', 5.0))
    w_fir, H_fir = freqz(h_fir, 1, worN=256)
    
    axes[0, 0].plot(w_fir/np.pi, 20*np.log10(np.abs(H_fir)+1e-12), 'b')
    axes[0, 0].set_title(f'FIR (Kaiser, order={N_fir-1})')
    axes[0, 0].set_ylabel('dB'); axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].set_ylim(-80, 5)
    
    axes[0, 1].plot(w_fir/np.pi, np.angle(H_fir), 'b')
    axes[0, 1].set_title('FIR Phase (Linear)')
    axes[0, 1].set_ylabel('rad'); axes[0, 1].grid(True, alpha=0.3)
    
    # IIR: 巴特沃斯
    b_iir, a_iir = butter(5, 0.3)
    w_iir, H_iir = freqz(b_iir, a_iir, worN=256)
    
    axes[1, 0].plot(w_iir/np.pi, 20*np.log10(np.abs(H_iir)+1e-12), 'r')
    axes[1, 0].set_title(f'IIR (Butterworth, order=5)')
    axes[1, 0].set_xlabel('ω/π'); axes[1, 0].set_ylabel('dB'); axes[1, 0].grid(True, alpha=0.3)
    axes[1, 0].set_ylim(-80, 5)
    
    axes[1, 1].plot(w_iir/np.pi, np.angle(H_iir), 'r')
    axes[1, 1].set_title('IIR Phase (Nonlinear)')
    axes[1, 1].set_xlabel('ω/π'); axes[1, 1].set_ylabel('rad'); axes[1, 1].grid(True, alpha=0.3)
    
    fig.suptitle('FIR vs IIR Filter Comparison', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch07_fir_vs_iir.png')

def plot_filter_types():
    """7.3 四种基本滤波器类型"""
    fig, axes = plt.subplots(1, 4, figsize=(15, 4))
    N = 51
    
    filter_configs = [
        ('Lowpass', 0.3, 'b'),
        ('Highpass', 0.3, 'r'),
        ('Bandpass', [0.2, 0.5], 'g'),
        ('Bandstop', [0.2, 0.5], 'm'),
    ]
    
    for ax, (name, cutoff, color) in zip(axes, filter_configs):
        if isinstance(cutoff, list):
            h = firwin(N, cutoff, pass_zero=('bandpass' if name == 'Bandpass' else 'bandstop'),
                      window='hamming')
        elif name == 'Highpass':
            h = firwin(N, cutoff, pass_zero='highpass', window='hamming')
        else:
            h = firwin(N, cutoff, window='hamming')
        
        w, H = freqz(h, 1, worN=256)
        ax.plot(w/np.pi, np.abs(H), color, linewidth=1.5)
        ax.fill_between(w/np.pi, 0, np.abs(H), alpha=0.2, color=color)
        ax.set_title(f'{name}'); ax.set_xlabel('ω/π')
        ax.set_ylim(-0.05, 1.15); ax.grid(True, alpha=0.3)
    
    axes[0].set_ylabel('|H(e^{jω})|')
    fig.suptitle('Four Basic Filter Types (FIR, Hamming Window)', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch07_filter_types.png')


if __name__ == '__main__':
    plot_window_method()
    plot_fir_vs_iir()
    plot_filter_types()
    print("Ch07 images generated successfully!")
