#!/usr/bin/env -S nix develop ./plotting --command python3
import matplotlib.pyplot
import pandas

import style


style.apply_style()

# 加载数据
experimental_chronopotentiometry = pandas.read_csv(
    'experimental_chronopotentiometry.csv'
)
labels = [r'', r'', r'']

# 绘图
figure, chronopotentiometry_curves = matplotlib.pyplot.subplots()
chronopotentiometry_curves.set_xlim(left=0, right=12)
chronopotentiometry_curves.set_ylim(bottom=0, top=2.4)
chronopotentiometry_curves.set_xlabel(r'Time (\unit{\hour})')
chronopotentiometry_curves.set_ylabel(r'Potential (\unit{\volt})')
chronopotentiometry_curves.plot(
    experimental_chronopotentiometry['time_1'],
    experimental_chronopotentiometry['potential_1'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.blue,
    label=labels[0],
)
chronopotentiometry_curves.plot(
    experimental_chronopotentiometry['time_2'],
    experimental_chronopotentiometry['potential_2'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.orange,
    label=labels[1],
)
chronopotentiometry_curves.plot(
    experimental_chronopotentiometry['time_3'],
    experimental_chronopotentiometry['potential_3'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.purple,
    label=labels[2],
)
chronopotentiometry_curves.legend(frameon=False)
# chronopotentiometry_curves.axvline(
#     x=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )
# chronopotentiometry_curves.axhline(
#     y=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )

# 标注
chronopotentiometry_curves.text(
    x=0.03,
    y=0.90,
    s=r'\qty{1}{\milli\ampere\per\centi\meter\squared}',
    transform=chronopotentiometry_curves.transAxes,
)

# 保存图像
figure.savefig('figure.pdf')
matplotlib.pyplot.show()
