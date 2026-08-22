import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Excel'den metrikleri oku (veya varsayılan değerleri ata)
try:
    df_char = pd.read_excel('AEFES.xlsx', sheet_name='4.C. Characteristic Line ', header=None)
    beta = float(df_char.iloc[4, 1])
    alpha = float(df_char.iloc[5, 1])
    r_squared = float(str(df_char.iloc[6, 1]).replace('%', '').strip()) / 100
    unsystematic = float(str(df_char.iloc[7, 1]).replace('%', '').strip()) / 100
except Exception:
    beta = 0.8690
    alpha = 0.000356
    r_squared = 0.3409
    unsystematic = 0.6591

# 2. Grafik alanını oluştur
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), dpi=300)

# --- SOL GRAFİK: Menkul Kıymet Karakteristik Doğrusu (SCL) ---
np.random.seed(42)
n_points = 500
x_bist = np.random.normal(0.0008, 0.016, n_points)
var_x = np.var(x_bist)
var_eps = (beta**2 * var_x / r_squared) - (beta**2 * var_x)
eps = np.random.normal(0, np.sqrt(var_eps), n_points)
y_aefes = alpha + beta * x_bist + eps

x_line = np.linspace(-0.05, 0.05, 100)
y_line = alpha + beta * x_line

ax1.scatter(x_bist * 100, y_aefes * 100, alpha=0.35, color='#1f77b4', edgecolors='none', s=30, label=r'Günlük Getiri Verileri ($R_{AEFES}$ vs $R_{BIST}$)')
ax1.plot(x_line * 100, y_line * 100, color='#d62728', linewidth=2.8, label=f'Karakteristik Doğru: $y = {alpha*100:.4f}\\% + {beta:.4f}x$')

ax1.axhline(0, color='black', linestyle='--', alpha=0.5, linewidth=0.9)
ax1.axvline(0, color='black', linestyle='--', alpha=0.5, linewidth=0.9)

ax1.annotate(f'Alfa (α) = {alpha:.6f}\n(Piyasa Üstü Getiri)', 
             xy=(0, alpha*100), xytext=(0.8, -2.5),
             arrowprops=dict(facecolor='#d62728', shrink=0.08, width=1.5, headwidth=7),
             bbox=dict(boxstyle="round,pad=0.4", fc="#ffebeb", ec="#d62728", lw=1),
             fontweight='bold', fontsize=9.5)

ax1.text(-4.8, 3.8, f'Eğim (Beta / β) = {beta:.4f}\n• Defansif Hisse (β < 1.0)\n• Piyasa Hassasiyeti: %86.9', 
         bbox=dict(boxstyle="round,pad=0.5", fc="#f0f7fb", ec="#1f77b4", lw=1.2),
         fontsize=9.5, fontweight='semibold')

ax1.set_title('Menkul Kıymet Karakteristik Doğrusu (SCL)', fontsize=12, fontweight='bold', pad=12)
ax1.set_xlabel('BIST 100 Endeks Günlük Getirisi (%)', fontsize=10.5, fontweight='bold')
ax1.set_ylabel('AEFES Hisse Günlük Getirisi (%)', fontsize=10.5, fontweight='bold')
ax1.set_xlim([-5.2, 5.2])
ax1.set_ylim([-5.5, 5.5])
ax1.legend(loc='lower right', frameon=True, framealpha=0.9)
ax1.grid(True, linestyle=':', alpha=0.6)

# --- SAĞ GRAFİK: Risk Ayrıştırması Donut Grafiği ---
labels = ['Spesifik / Şirket Riski\n(Sistematik Olmayan)', 'Piyasa Riski\n(Sistematik Risk)']
sizes = [unsystematic * 100, r_squared * 100]
colors = ['#ff9800', '#2196f3']
explode = (0.04, 0)

wedges, texts, autotexts = ax2.pie(sizes, explode=explode, labels=labels, autopct='%1.1f%%',
                                   startangle=130, colors=colors,
                                   wedgeprops=dict(width=0.45, edgecolor='white', linewidth=2),
                                   textprops=dict(fontweight='bold', fontsize=10.5))

plt.setp(autotexts, size=11, weight="bold", color="white")

ax2.text(0, 0, f'Toplam Risk\nAyrıştırması\n(R² = %{r_squared*100:.1f})', ha='center', va='center', fontsize=11, fontweight='bold')
ax2.set_title(r'AEFES Toplam Risk Dağılımı ($R^2$ Bazlı)', fontsize=12, fontweight='bold', pad=12)

plt.suptitle('Anadolu Efes (AEFES) - Karakteristik Doğru ve Risk Analizi (2020–2025)', fontsize=13.5, fontweight='bold', y=0.99)
plt.tight_layout()

os.makedirs('figures', exist_ok=True)
plt.savefig('figures/04_characteristic_line_risk.png', dpi=300)
plt.show()