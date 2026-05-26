# 📡 数字信号处理 (DSP) 学习课程

> 基于武汉大学 余磊 副教授 MOOC 课程 [DSP_Course](https://yuleiwhu.github.io/dsp_mooc/) 系统整理  
> 📖 教材：Mitra S.K.《数字信号处理——基于计算机的方法》(第四版)  
> 🎓 在线课程：[中国大学MOOC](https://www.icourse163.org/course/WHU-1205726806)

---

## 🗺️ 课程地图

```
                     ┌─────────────────────────────────────────┐
                     │        数字信号处理 (DSP) 学习路线        │
                     └─────────────────────────────────────────┘
                                        │
                               ┌────────┴────────┐
                               ▼                 ▼
                     ┌──────────────────┐  ┌──────────────────┐
                     │  Ch0 数学前置    │  │  复数 · 欧拉公式  │
                     │  Fourier · 线代  │  │  傅里叶级数 · CTFT│
                     └────────┬─────────┘  └──────────────────┘
                              │
          ┌───────────────────┼───────────────────────────┐
          ▼                   ▼                           ▼
   ┌──────────────┐  ┌──────────────┐          ┌──────────────┐
   │  Ch1  引言   │─▶│ Ch2 时域信号 │─────────▶│ Ch3  DTFT    │
   │  信号与系统  │  │  与系统分析  │          │  频域分析    │
   └──────────────┘  └──────────────┘          └──────────────┘
                                                         │
          ┌─────────────────────────┬────────────────────┤
          ▼                         ▼                    ▼
   ┌──────────────┐         ┌──────────────┐  ┌──────────────┐
   │  Ch5 Z变换   │◀────────│  Ch4  DFT    │─▶│ Ch6 变换域   │
   │  复频域分析  │         │  离散频谱    │  │  系统分析    │
   └──────────────┘         └──────────────┘  └──────────────┘
          │                                           │
          └──────────────────┬────────────────────────┘
                             ▼
                    ┌──────────────────┐     ┌──────────────────┐
                    │ Ch7  滤波器设计   │────▶│ Ch8  滤波器实现   │
                    │   FIR / IIR      │     │   结构与量化     │
                    └──────────────────┘     └──────────────────┘
```

---

## 📂 仓库结构

```
DSP/
├── README.md              # 📋 本文件 - 课程总览
├── notes/                  # 📝 章节笔记（图文并茂）
│   ├── ch00_prerequisites.md         # 数学前置：复数、傅里叶级数、CTFT、线代
│   ├── ch01_introduction.md
│   ├── ch02_signals_and_systems.md
│   ├── ch03_dtft.md
│   ├── ch04_dft.md
│   ├── ch05_z_transform.md
│   ├── ch06_transform_domain_systems.md
│   ├── ch07_filter_design.md
│   └── ch08_filter_implementation.md
├── code/                   # 💻 Python 实验代码
│   ├── ch00/               # 前置知识：欧拉公式、傅里叶级数、线性代数可视化
│   ├── ch02/               # 第2章：基本序列生成、卷积
│   ├── ch03/               # 第3章：DTFT计算、采样定理
│   ├── ch04/               # 第4章：DFT/FFT、频谱分析
│   ├── ch05/               # 第5章：Z变换、零极点图
│   ├── ch06/               # 第6章：频率响应分析
│   ├── ch07/               # 第7章：FIR/IIR滤波器设计
│   ├── ch08/               # 第8章：滤波器结构实现
│   └── requirements.txt    # Python依赖
├── images/                 # 🖼️ 可视化图表（40+张）
├── exercises/              # ✏️ 习题与解答
└── summary.md              # 📊 全部知识点速查表
```

---

## 📚 章节导航

| 章节 | 主题 | 核心知识点 | 状态 |
|:----:|------|-----------|:----:|
| 🧮 [Ch0](notes/ch00_prerequisites.md) | **高等数学前置知识** | 复数/欧拉公式、傅里叶级数、CTFT、线性代数、卷积 | ✅ |
| [Ch1](notes/ch01_introduction.md) | **引言** | 信号分类、采样概念、DSP系统框架、课程概览 | ✅ |
| [Ch2](notes/ch02_signals_and_systems.md) | **时域中的离散时间信号和系统** | 基本序列、信号运算、LTI系统、卷积与相关 | ✅ |
| [Ch3](notes/ch03_dtft.md) | **离散时间傅里叶变换 (DTFT)** | CTFT→DTFT推导、收敛性、性质定理、采样定理 | ✅ |
| [Ch4](notes/ch04_dft.md) | **离散傅里叶变换 (DFT)** | DFT定义、矩阵形式、性质、FFT算法 | ✅ |
| [Ch5](notes/ch05_z_transform.md) | **Z变换** | Z平面、收敛域、有理Z变换、逆Z变换 | ✅ |
| [Ch6](notes/ch06_transform_domain_systems.md) | **变换域中的离散时间系统** | 频率响应、幅频/相频特性、全通/线性相位系统 | ✅ |
| [Ch7](notes/ch07_filter_design.md) | **滤波器设计** | 窗函数法、FIR设计、IIR设计 | ✅ |
| [Ch8](notes/ch08_filter_implementation.md) | **滤波器实现** | 方框图、直接型/级联型结构、有限字长效应 | ✅ |

---

## 🚀 快速开始

### 环境配置

```bash
# 安装 Python 依赖
pip install -r code/requirements.txt
```

### 运行实验

```bash
# 前置知识 - 傅里叶级数、欧拉公式、线性代数可视化
python code/ch00/prerequisites_demo.py

# 第2章 - 基本序列生成
python code/ch02/basic_sequences.py

# 第3章 - DTFT 与采样定理
python code/ch03/dtft_demo.py

# 第4章 - DFT 与 FFT
python code/ch04/dft_fft_demo.py
```

---

## 📖 参考资源

- 📕 教材：Mitra S.K.《数字信号处理——基于计算机的方法》(第四版)
- 🎥 Stanford EE261: [The Fourier Transform and Its Applications](https://see.stanford.edu/course/ee261)
- 🌐 华盛顿大学 EE518: Digital Signal Processing
- 🐍 [SciPy Signal Processing](https://docs.scipy.org/doc/scipy/reference/signal.html)
- 📘 科普：《数字信号处理精要》(余磊译, 机械工业出版社, 2016)

---

> 💡 **学习建议**：按章节顺序阅读笔记，同时运行对应代码实验，理论与实践结合效果最佳。
