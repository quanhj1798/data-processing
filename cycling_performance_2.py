#!/usr/bin/env -S nix develop ./plotting --command python3
import matplotlib.pyplot
import pandas

import style


style.apply_style()

# 加载数据
electrochemical_performance = pandas.read_csv('cycling_performance.csv')
labels = [r'\ce{V2O5.nH2O} (\qty{15}{\milli\gram\per\square\centi\meter})']
maximum_cycle_number = electrochemical_performance['cycle_number'].max()

# 绘图
figure, cycling_performance = matplotlib.pyplot.subplots()
coulombic_efficiency = cycling_performance.twinx()
cycling_performance.set_xlim(left=0, right=maximum_cycle_number)
cycling_performance.set_ylim(bottom=0, top=12)
coulombic_efficiency.set_ylim(bottom=0, top=150)
cycling_performance.set_xticks([0, maximum_cycle_number])
cycling_performance.set_yticks([0, 6, 12])
coulombic_efficiency.set_yticks([0, 100, 150])
cycling_performance.set_xlabel(r'Cycle number')
cycling_performance.set_ylabel(
    (
        r'Areal discharge capacity '
        r'(\unit{\milli\ampere\hour\per\square\centi\meter})'
    ),
    fontsize=10,
)
coulombic_efficiency.set_ylabel(r'Coulombic efficiency (\unit{\percent})')
cycling_performance.scatter(
    electrochemical_performance['cycle_number'],
    electrochemical_performance['areal_discharge_capacity'],
    marker='o',
    s=10,
    linewidth=1,
    facecolors='none',
    edgecolor=style.ColorPalette.purple,
    label=labels[0],
)
coulombic_efficiency.scatter(
    electrochemical_performance['cycle_number'],
    electrochemical_performance['coulombic_efficiency'],
    marker='o',
    s=10,
    linewidth=1,
    facecolors='none',
    edgecolor=style.ColorPalette.black,
)
cycling_performance.legend(frameon=False, fontsize=9)

# 标注
cycling_performance.text(
    x=0.01,
    y=0.9,
    s=r'\qty{5}{\milli\ampere\per\centi\meter\squared}',
    transform=cycling_performance.transAxes,
)
# coulombic_efficiency.annotate(
#     r'\ce{Zn} anode replacement',
#     xy=(21, 90),
#     xytext=(21, 110),
#     fontsize=6,
#     color=style.ColorPalette.black,
#     horizontalalignment='center',
#     verticalalignment='bottom',
#     arrowprops={
#         'arrowstyle': '->',
#         'color': style.ColorPalette.black,
#         'linewidth': 0.5,
#     },
# )

# 保存图像
figure.savefig('figure.pdf')
matplotlib.pyplot.show()
