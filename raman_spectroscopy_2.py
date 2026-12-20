#!/usr/bin/env -S nix develop ./plotting --command python3
import matplotlib.pyplot
import pandas

import style


style.apply_style()

# 加载数据
experimental_raman_spectra = pandas.read_csv('experimental_raman_spectra.csv')
labels = [r'', r'', r'']
baseline = experimental_raman_spectra[
    ['intensity_1', 'intensity_2', 'intensity_3']
].max().max()

# 绘图
figure, raman_spectra = matplotlib.pyplot.subplots()
raman_spectra.set_xlim(left=200, right=4000)
raman_spectra.set_ylim(bottom=0, top=baseline * 1.5)
raman_spectra.spines[['top', 'left', 'right']].set_visible(False)
raman_spectra.tick_params(left=False, labelleft=False)
raman_spectra.set_xlabel(r'Raman shift (\unit{\per\centi\meter})')
raman_spectra.set_ylabel(r'Intensity (\unit{\au})')
raman_spectra.plot(
    experimental_raman_spectra['raman_shift'],
    experimental_raman_spectra['intensity_1'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.blue,
    label=labels[0],
)
raman_spectra.plot(
    experimental_raman_spectra['raman_shift'],
    experimental_raman_spectra['intensity_2'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.orange,
    label=labels[1],
)
raman_spectra.plot(
    experimental_raman_spectra['raman_shift'],
    experimental_raman_spectra['intensity_3'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.purple,
    label=labels[2],
)
raman_spectra.legend(frameon=False)
# raman_spectra.axvline(
#     x=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )
# raman_spectra.axhline(
#     y=0,
#     linestyle='dashed',
#     linewidth=1.2,
#     color=style.ColorPalette.gray,
# )

# 标注
masks = [
    (
        (experimental_raman_spectra['raman_shift'] >= 200)
        & (experimental_raman_spectra['raman_shift'] <= 350)
    ),
    (
        (experimental_raman_spectra['raman_shift'] >= 350)
        & (experimental_raman_spectra['raman_shift'] <= 450)
    ),
]
indices = [
    experimental_raman_spectra['intensity_1'][masks[0]].idxmax(),
    experimental_raman_spectra['intensity_1'][masks[1]].idxmax(),
]
raman_spectra.text(
    x=experimental_raman_spectra['raman_shift'][indices[0]],
    y=0.7,
    s=r'$\delta_{\text{\ce{V=O}}}$',
    transform=raman_spectra.get_xaxis_transform(),
    horizontalalignment='center',
)
raman_spectra.text(
    x=experimental_raman_spectra['raman_shift'][indices[1]],
    y=0.7,
    s=r'$\nu_{\text{\ce{V=O}}}$',
    transform=raman_spectra.get_xaxis_transform(),
    horizontalalignment='center',
)

# 保存图像
figure.savefig('figure.pdf')
matplotlib.pyplot.show()
