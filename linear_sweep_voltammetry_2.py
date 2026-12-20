#!/usr/bin/env -S nix develop ./plotting --command python3
import matplotlib.pyplot
import pandas

import style


style.apply_style()

# 加载数据
experimental_linear_sweep_voltammetry = pandas.read_csv(
    'experimental_linear_sweep_voltammetry.csv'
)
labels = [r'', r'', r'']

# 绘图
figure, voltammetry_curves = matplotlib.pyplot.subplots()
voltammetry_curves.set_xlim(left=1.2, right=2.6)
voltammetry_curves.set_ylim(bottom=0, top=8)
voltammetry_curves.set_xlabel(r'Voltage (\unit{\volt})')
voltammetry_curves.set_ylabel(r'Current (\unit{\milli\ampere})')
voltammetry_curves.plot(
    experimental_linear_sweep_voltammetry['voltage_1'],
    experimental_linear_sweep_voltammetry['current_1'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.blue,
    label=labels[0],
)
voltammetry_curves.plot(
    experimental_linear_sweep_voltammetry['voltage_2'],
    experimental_linear_sweep_voltammetry['current_2'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.orange,
    label=labels[1],
)
voltammetry_curves.plot(
    experimental_linear_sweep_voltammetry['voltage_3'],
    experimental_linear_sweep_voltammetry['current_3'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.purple,
    label=labels[2],
)
voltammetry_curves.legend(frameon=False)
# voltammetry_curves.axvline(
#     x=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )
# voltammetry_curves.axhline(
#     y=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )

# 标注
voltammetry_curves.text(
    x=0.03,
    y=0.90,
    s=r'\qty[retain-explicit-plus=true]{+1}{\milli\volt\per\second}',
    transform=voltammetry_curves.transAxes,
)

# 保存图像
figure.savefig('figure.pdf')
matplotlib.pyplot.show()
