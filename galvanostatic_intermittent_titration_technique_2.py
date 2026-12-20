#!/usr/bin/env -S nix develop ./plotting --command python3
import matplotlib.pyplot
import pandas

import style


style.apply_style()

# 加载数据
experimental_titration = pandas.read_csv(
    'experimental_galvanostatic_intermittent_titration.csv'
)
labels = [r'', r'', r'']
maximum_specific_capacity = experimental_titration[
    ['specific_capacity_1', 'specific_capacity_2', 'specific_capacity_3']
].max().max()
maximum_overpotential = experimental_titration[
    ['overpotential_1', 'overpotential_2', 'overpotential_3']
].max().max()

# 绘图
figure, overpotential_curves = matplotlib.pyplot.subplots()
overpotential_curves.set_xlim(left=0, right=maximum_specific_capacity * 1.2)
overpotential_curves.set_ylim(bottom=0, top=maximum_overpotential * 1.5)
overpotential_curves.set_xticks([0, maximum_specific_capacity * 1.2])
overpotential_curves.set_yticks([0, maximum_overpotential * 1.5])
overpotential_curves.set_xlabel(
    r'Specific capacity (\unit{\milli\ampere\hour\per\gram})'
)
overpotential_curves.set_ylabel(r'Overpotential (\unit{\milli\volt})')
overpotential_curves.plot(
    experimental_titration['specific_capacity_1'],
    experimental_titration['overpotential_1'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.blue,
    label=labels[0],
)
overpotential_curves.plot(
    experimental_titration['specific_capacity_2'],
    experimental_titration['overpotential_2'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.orange,
    label=labels[1],
)
overpotential_curves.plot(
    experimental_titration['specific_capacity_3'],
    experimental_titration['overpotential_3'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.purple,
    label=labels[2],
)
overpotential_curves.legend(frameon=False)
# overpotential_curves.axvline(
#     x=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )
# overpotential_curves.axhline(
#     y=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )

# 标注
overpotential_curves.text(
    x=0.03,
    y=0.90,
    s=r'\qty{50}{\milli\ampere\per\gram}',
    transform=overpotential_curves.transAxes,
)

# 保存图像
figure.savefig('figure.pdf')
matplotlib.pyplot.show()
