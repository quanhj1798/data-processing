#!/usr/bin/env -S nix develop ./plotting --command python3
import matplotlib.pyplot
import pandas

import style


style.apply_style()

# 加载数据
experimental_resonance_spectra = pandas.read_csv(
    'experimental_electron_paramagnetic_resonance.csv'
)
labels = [r'', r'', r'']
baseline = experimental_resonance_spectra[
    ['intensity_1', 'intensity_2', 'intensity_3']
].abs().max().max()

# 绘图
figure, resonance_spectra = matplotlib.pyplot.subplots()
resonance_spectra.set_xlim(left=200, right=500)
resonance_spectra.set_ylim(bottom=-baseline * 1.5, top=baseline * 1.5)
resonance_spectra.spines[['top', 'left', 'right']].set_visible(False)
resonance_spectra.tick_params(left=False, labelleft=False)
resonance_spectra.set_xlabel(r'Magnetic field (\unit{\milli\tesla})')
resonance_spectra.set_ylabel(r'Intensity (\unit{\au})')
resonance_spectra.plot(
    experimental_resonance_spectra['magnetic_field'],
    experimental_resonance_spectra['intensity_1'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.blue,
    label=labels[0],
)
resonance_spectra.plot(
    experimental_resonance_spectra['magnetic_field'],
    experimental_resonance_spectra['intensity_2'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.orange,
    label=labels[1],
)
resonance_spectra.plot(
    experimental_resonance_spectra['magnetic_field'],
    experimental_resonance_spectra['intensity_3'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.purple,
    label=labels[2],
)
resonance_spectra.legend(frameon=False)
# resonance_spectra.axvline(
#     x=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )
# resonance_spectra.axhline(
#     y=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )

# 保存图像
figure.savefig('figure.pdf')
matplotlib.pyplot.show()
