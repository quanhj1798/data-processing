#!/usr/bin/env -S nix develop ./plotting --command python3
import matplotlib.pyplot
import pandas

import style


style.apply_style()

# 加载数据
experimental_charge_discharge = pandas.read_csv(
    'experimental_galvanostatic_charge_discharge.csv'
)
labels = [r'', r'', r'']
maximum_test_time = experimental_charge_discharge[
    ['test_time_1', 'test_time_2', 'test_time_3']
].max().max()

# 绘图
figure, charge_discharge_curves = matplotlib.pyplot.subplots()
charge_discharge_curves.set_xlim(left=0, right=maximum_test_time)
charge_discharge_curves.set_ylim(bottom=0.2, top=1.9)
charge_discharge_curves.set_xticks([0, maximum_test_time])
charge_discharge_curves.set_yticks([0.2, 0.6, 1.5, 1.9])
charge_discharge_curves.set_xlabel(r'Test time (\unit{\hour})')
charge_discharge_curves.set_ylabel(r'Voltage (\unit{\volt})')
charge_discharge_curves.plot(
    experimental_charge_discharge['test_time_1'],
    experimental_charge_discharge['voltage_1'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.blue,
    label=labels[0],
)
charge_discharge_curves.plot(
    experimental_charge_discharge['test_time_2'],
    experimental_charge_discharge['voltage_2'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.orange,
    label=labels[1],
)
charge_discharge_curves.plot(
    experimental_charge_discharge['test_time_3'],
    experimental_charge_discharge['voltage_3'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.purple,
    label=labels[2],
)
charge_discharge_curves.legend(frameon=False)
# charge_discharge_curves.axvline(
#     x=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )
# charge_discharge_curves.axhline(
#     y=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )

# 标注
charge_discharge_curves.text(
    x=0.03,
    y=0.90,
    s=r'\qty{5}{\milli\ampere\per\centi\meter\squared}',
    transform=charge_discharge_curves.transAxes,
)

# 保存图像
figure.savefig('figure.pdf')
matplotlib.pyplot.show()
