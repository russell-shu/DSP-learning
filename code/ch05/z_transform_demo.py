"""
第5章：Z变换 - 零极点图与收敛域
"""
import numpy as np
import matplotlib.pyplot as plt

OUTPUT_DIR = '../../images'

def save(fig, name):
    fig.savefig(f'{OUTPUT_DIR}/{name}', dpi=150, bbox_inches='tight')
    plt.close(fig)

def plot_z_plane():
    """5.1 Z平面：单位圆与DTFT关系"""
    fig, ax = plt.subplots(figsize=(7, 7))
    theta = np.linspace(0, 2*np.pi, 200)
    ax.plot(np.cos(theta), np.sin(theta), 'b-', linewidth=2, label='Unit Circle |z|=1 (DTFT)')
    ax.axhline(y=0, color='k', linewidth=0.5); ax.axvline(x=0, color='k', linewidth=0.5)
    
    # 标记关键角度
    angles = [0, np.pi/4, np.pi/2, np.pi, -np.pi/2]
    labels = ['ω=0', 'ω=π/4', 'ω=π/2', 'ω=π', 'ω=-π/2']
    for angle, label in zip(angles, labels):
        ax.plot(np.cos(angle), np.sin(angle), 'ro', markersize=5)
        ax.annotate(label, (np.cos(angle)*1.15, np.sin(angle)*1.15), fontsize=9)
    
    ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5)
    ax.set_xlabel('Re(z)'); ax.set_ylabel('Im(z)')
    ax.set_title('Z-Plane: Unit Circle Corresponds to DTFT')
    ax.set_aspect('equal'); ax.grid(True, alpha=0.3); ax.legend()
    save(fig, 'ch05_z_plane.png')

def plot_roc_examples():
    """5.2 收敛域 ROC 示例"""
    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    theta = np.linspace(0, 2*np.pi, 200)
    
    examples = [
        ('Causal: x[n]=αⁿ μ[n]\nROC: |z|>|α|', 0.6, 'outside'),
        ('Anti-causal: x[n]=-αⁿ μ[-n-1]\nROC: |z|<|α|', 0.6, 'inside'),
        ('Two-sided\nROC: r₁<|z|<r₂', 0.4, 'annulus'),
    ]
    
    for ax, (title, radius, roc_type) in zip(axes, examples):
        # 单位圆
        ax.plot(np.cos(theta), np.sin(theta), 'gray', linewidth=1, alpha=0.5)
        ax.axhline(y=0, color='k', linewidth=0.3); ax.axvline(x=0, color='k', linewidth=0.3)
        
        if roc_type == 'outside':
            ax.add_patch(plt.Circle((0, 0), radius, fill=True, alpha=0.2, color='blue'))
            ax.add_patch(plt.Circle((0, 0), 1.4, fill=True, alpha=0.1, color='blue'))
            ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5)
        elif roc_type == 'inside':
            ax.add_patch(plt.Circle((0, 0), radius, fill=True, alpha=0.2, color='red'))
            ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5)
        else:
            ax.add_patch(plt.Circle((0, 0), 0.8, fill=True, alpha=0.15, color='green'))
            ax.add_patch(plt.Circle((0, 0), radius, fill=True, alpha=0.15, color='white'))
            ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5)
        
        ax.set_title(title, fontsize=10)
        ax.set_xlabel('Re(z)'); ax.set_ylabel('Im(z)')
        ax.set_aspect('equal'); ax.grid(True, alpha=0.2)
    
    fig.suptitle('Regions of Convergence (ROC)', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch05_roc.png')

def plot_pole_zero():
    """零极点图示例"""
    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    theta = np.linspace(0, 2*np.pi, 200)
    
    pole_zero_sets = [
        # 因果指数序列
        {'poles': [(0.8, 0)], 'zeros': [(0, 0)], 'title': 'x[n]=0.8ⁿ μ[n]\nH(z)=1/(1-0.8z⁻¹)'},
        # 二阶系统
        {'poles': [(0.7, 0.7), (0.7, -0.7)], 'zeros': [(1, 0), (-1, 0)], 'title': '2nd-order system'},
        # FIR
        {'poles': [(0, 0), (0, 0)], 'zeros': [(0.8, 0.5), (0.8, -0.5)], 'title': 'FIR filter'},
    ]
    
    for ax, pz in zip(axes, pole_zero_sets):
        ax.plot(np.cos(theta), np.sin(theta), 'gray', linewidth=1, alpha=0.4)
        ax.axhline(y=0, color='k', linewidth=0.3); ax.axvline(x=0, color='k', linewidth=0.3)
        
        for px, py in pz['poles']:
            ax.plot(px, py, 'rx', markersize=12, markeredgewidth=2)
        for zx, zy in pz['zeros']:
            ax.plot(zx, zy, 'bo', markersize=10, markerfacecolor='none', markeredgewidth=2)
        
        ax.plot([], [], 'rx', markersize=10, markeredgewidth=2, label='Poles')
        ax.plot([], [], 'bo', markersize=8, markerfacecolor='none', markeredgewidth=2, label='Zeros')
        ax.set_title(pz['title'], fontsize=10)
        ax.set_xlabel('Re(z)'); ax.set_ylabel('Im(z)')
        ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5)
        ax.set_aspect('equal'); ax.grid(True, alpha=0.2); ax.legend(fontsize=8)
    
    fig.suptitle('Pole-Zero Plots in Z-Plane', fontsize=13)
    fig.tight_layout()
    save(fig, 'ch05_pole_zero.png')


if __name__ == '__main__':
    plot_z_plane()
    plot_roc_examples()
    plot_pole_zero()
    print("Ch05 images generated successfully!")
