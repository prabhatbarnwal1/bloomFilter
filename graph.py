import math
import numpy as np
import matplotlib.pyplot as plt

N = 7000
P_TARGET = 0.01

M_OPTIMAL = 67096
K_OPTIMAL = 7

FPR_M_DATA = {
    35000: 0.1087,
    45000: 0.0470,
    55000: 0.0210,
    65000: 0.0140,
    75000: 0.0047,
    85000: 0.0040,
}

FPR_K_DATA = {
    5: 0.1087,
    6: 0.1217,
    7: 0.1453,
    8: 0.1663,
    9: 0.2040,
}

def plot_fpr_vs_size():
    
    m_values = np.array(list(FPR_M_DATA.keys()))
    fpr_values = np.array(list(FPR_M_DATA.values()))

    plt.figure(figsize=(10, 6))
    plt.plot(m_values, fpr_values, marker='o', linestyle='-', label=f'Experimental Data', color='teal')
    
    plt.axvline(x=M_OPTIMAL, color='red', linestyle='--', label=f'Optimal M for 1% Target: {M_OPTIMAL} bits')
    plt.axhline(y=P_TARGET, color='orange', linestyle=':', label=f'Target FPR: {P_TARGET*100:.2f}%')

    plt.title(f'Graph 1: Experimental FPR vs. Filter Size (m) [N={N} items]')
    plt.xlabel('Filter Size (m) in Bits (Memory Cost)')
    plt.ylabel('False Positive Rate (P)')
    plt.grid(True, linestyle='--')
    plt.legend()
    plt.gca().ticklabel_format(style='plain', axis='x')
    plt.show()

def plot_fpr_vs_hashes():
    
    k_values = np.array(list(FPR_K_DATA.keys()))
    fpr_values = np.array(list(FPR_K_DATA.values()))
    
    plt.figure(figsize=(10, 6))
    plt.plot(k_values, fpr_values, marker='o', linestyle='-', label=f'Experimental Data (Fixed M)', color='purple')
    
    plt.axvline(x=K_OPTIMAL, color='red', linestyle='--', label=f'Optimal K for Fixed M: {K_OPTIMAL}')
    plt.axhline(y=P_TARGET, color='orange', linestyle=':', label=f'Target FPR: {P_TARGET*100:.2f}%')

    plt.title(f'Graph 2: Experimental FPR vs. Hash Count (k) [N={N} items]')
    plt.xlabel('Number of Hash Functions (k) (Time Cost)')
    plt.ylabel('False Positive Rate (P)')
    plt.xticks(k_values)
    plt.grid(True, linestyle='--')
    plt.legend()
    plt.show()

if __name__ == "__main__":
    print("Generating Bloom Filter Performance Graphs from provided experimental data...")
    
    plot_fpr_vs_size()
    
    plot_fpr_vs_hashes()

    print("Graphs generated successfully. Two windows should now be displayed.")
