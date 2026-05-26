"""
第8章：滤波器实现 - 结构图
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from scipy.signal import freqz, lfilter

OUTPUT_DIR = '../../images'

def save(fig, name):
    fig.savefig(f'{OUTPUT_DIR}/{name}', dpi=150, bbox_inches='tight')
    plt.close(fig)

def draw_signal_flow(ax, coeffs_b, coeffs_a, title, y_offset=0):
    """绘制 Direct Form 信号流图"""
    N_b = len(coeffs_b)
    N_a = len(coeffs_a)
    
    # 绘制延迟链
    n_delays = max(N_b, N_a) - 1
    delay_positions = np.linspace(1, n_delays * 2, n_delays)
    
    # Input node
    ax.plot(0, y_offset, 'ko', markersize=6)
    ax.annotate('x[n]', (-0.3, y_offset + 0.2), fontsize=9)
    
    # Delay chain
    for i, dpos in enumerate(delay_positions):
        ax.plot(dpos, y_offset, 'ko', markersize=6)
        ax.annotate(f'z⁻¹', (dpos - 0.5, y_offset + 0.3), fontsize=8, color='gray')
        if i < n_delays - 1:
            ax.arrow(dpos + 0.3, y_offset, delay_positions[i+1] - dpos - 0.6, 0,
                    head_width=0.15, head_length=0.15, fc='k', ec='k')
    
    # Arrow from input
    if n_delays > 0:
        ax.arrow(0.3, y_offset, delay_positions[0] - 0.6, 0,
                head_width=0.15, head_length=0.15, fc='k', ec='k')
    
    # Feedforward taps
    tap_y = y_offset + 1.5
    for i, b in enumerate(coeffs_b):
        x_pos = 0 if i == 0 else delay_positions[i-1]
        ax.text(x_pos, tap_y + 0.2, f'b{i}={b:.2f}', fontsize=7, ha='center', color='blue')
        ax.plot([x_pos, x_pos], [y_offset, tap_y], 'b-', alpha=0.5, linewidth=0.8)
    
    # Summation
    sum_pos = delay_positions[-1] + 1.5 if n_delays > 0 else 1.5
    ax.plot(sum_pos, y_offset, 'k+', markersize=10, markeredgewidth=2)
    if n_delays > 0:
        ax.arrow(delay_positions[-1] + 0.3, y_offset, sum_pos - delay_positions[-1] - 0.6, 0,
                head_width=0.15, head_length=0.15, fc='k', ec='k')
    
    # Output
    ax.plot(sum_pos + 0.8, y_offset, 'ko', markersize=6)
    ax.annotate('y[n]', (sum_pos + 1.0, y_offset + 0.2), fontsize=9)
    ax.arrow(sum_pos + 0.1, y_offset, 0.6, 0,
            head_width=0.15, head_length=0.15, fc='k', ec='k')
    
    ax.set_title(title, fontsize=10)
    ax.set_xlim(-0.5, sum_pos + 1.5)
    ax.set_ylim(y_offset - 1, y_offset + 2)
    ax.axis('off')

def plot_filter_structures():
    """8.1 FIR/IIR基本实现结构"""
    fig, axes = plt.subplots(2, 1, figsize=(12, 8))
    
    # FIR Direct Form
    draw_signal_flow(axes[0],
                     coeffs_b=[0.2, 0.5, 0.3, 0.1],
                     coeffs_a=[1.0],
                     title='FIR Filter: Direct Form (Transversal) Structure')
    
    # IIR Direct Form I
    draw_signal_flow(axes[1],
                     coeffs_b=[0.3, 0.5, 0.2],
                     coeffs_a=[1.0, -0.5, 0.3],
                     title='IIR Filter: Direct Form I Structure')
    
    fig.suptitle('Digital Filter Implementation Structures', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch08_filter_structures.png')

def plot_quantization_effect():
    """8.2 有限字长效应"""
    N = 64
    # 理想系数
    h_ideal = 0.3 * np.sinc(0.3 * (np.arange(N) - N/2))
    # 8-bit量化
    bits = 8
    max_val = np.max(np.abs(h_ideal))
    h_quant = np.round(h_ideal / max_val * (2**(bits-1)-1)) / (2**(bits-1)-1) * max_val
    
    fig, axes = plt.subplots(2, 1, figsize=(11, 6))
    
    axes[0].stem(np.arange(N), h_ideal, linefmt='b-', markerfmt='b.', basefmt='k-', label='Ideal')
    axes[0].stem(np.arange(N), h_quant, linefmt='r--', markerfmt='r.', basefmt='k-', label=f'{bits}-bit Quantized')
    axes[0].set_title(f'Coefficient Quantization: Infinite Precision vs {bits}-bit')
    axes[0].set_xlabel('n'); axes[0].set_ylabel('h[n]'); axes[0].legend(); axes[0].grid(True, alpha=0.3)
    
    w1, H1 = freqz(h_ideal, 1, worN=256)
    w2, H2 = freqz(h_quant, 1, worN=256)
    
    axes[1].plot(w1/np.pi, 20*np.log10(np.abs(H1)+1e-12), 'b', label='Ideal')
    axes[1].plot(w2/np.pi, 20*np.log10(np.abs(H2)+1e-12), 'r--', label=f'{bits}-bit Quantized')
    axes[1].set_title('Frequency Response: Effect of Coefficient Quantization')
    axes[1].set_xlabel('ω/π'); axes[1].set_ylabel('|H(e^{jω})| (dB)')
    axes[1].set_ylim(-80, 5); axes[1].legend(); axes[1].grid(True, alpha=0.3)
    
    save(fig, 'ch08_quantization.png')


if __name__ == '__main__':
    plot_filter_structures()
    plot_quantization_effect()
    print("Ch08 images generated successfully!")
