#!/usr/bin/env -S nix develop ./plotting --command python3
import matplotlib.pyplot
import pandas

import style


style.apply_style()

# 加载数据
spectrum_carbon_1s = pandas.read_csv(
    'fitted_photoelectron_spectrum_carbon_1s.csv'
)
spectrum_vanadium_2p = pandas.read_csv(
    'fitted_photoelectron_spectrum_vanadium_2p.csv'
)
fitted_peak_centers = pandas.read_csv('fitted_peak_centers.csv')

# 绘制碳 1s 谱
figure_carbon_1s, (fitting_carbon_1s, residual_carbon_1s) = (
    matplotlib.pyplot.subplots(
        nrows=2,
        gridspec_kw={'height_ratios': [5, 1], 'hspace': 0},
        sharex=True,
    )
)
fitting_carbon_1s.set_xlim(left=300, right=280)
fitting_carbon_1s.set_ylim(
    bottom=0,
    top=spectrum_carbon_1s['intensity'].max() * 1.5,
)
residual_limit_carbon_1s = spectrum_carbon_1s['residual'].abs().max() * 1.2
residual_carbon_1s.set_ylim(
    bottom=-residual_limit_carbon_1s,
    top=residual_limit_carbon_1s,
)
fitting_carbon_1s.tick_params(
    bottom=False,
    labelbottom=False,
    left=False,
    labelleft=False,
)
residual_carbon_1s.tick_params(left=False, labelleft=False)
fitting_carbon_1s.set_ylabel(r'Intensity (\unit{\au})')
residual_carbon_1s.set_xlabel(r'Binding energy (\unit{\electronvolt})')
residual_carbon_1s.set_ylabel(r'Residual', fontsize=10)
fitting_carbon_1s.plot(
    spectrum_carbon_1s['binding_energy'],
    spectrum_carbon_1s['intensity'],
    marker='o',
    linestyle='none',
    markersize=3,
    markeredgewidth=0.3,
    markerfacecolor='none',
    markeredgecolor=style.ColorPalette.black,
)
fitting_carbon_1s.plot(
    spectrum_carbon_1s['binding_energy'],
    spectrum_carbon_1s['result'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.black,
)
fitting_carbon_1s.plot(
    spectrum_carbon_1s['binding_energy'],
    spectrum_carbon_1s['component_background'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.black,
)
fitting_carbon_1s.plot(
    spectrum_carbon_1s['binding_energy'],
    spectrum_carbon_1s['component_carbon_carbon_bond'],
    linestyle='solid',
    linewidth=1.2,
    color=style.ColorPalette.black,
)
fitting_carbon_1s.plot(
    spectrum_carbon_1s['binding_energy'],
    spectrum_carbon_1s['component_carbon_oxygen_single_bond'],
    linestyle='solid',
    linewidth=1.2,
    color=style.ColorPalette.black,
)
fitting_carbon_1s.plot(
    spectrum_carbon_1s['binding_energy'],
    spectrum_carbon_1s['component_carbon_carboxyl_bond'],
    linestyle='solid',
    linewidth=1.2,
    color=style.ColorPalette.black,
)
residual_carbon_1s.plot(
    spectrum_carbon_1s['binding_energy'],
    spectrum_carbon_1s['residual'],
    linestyle='solid',
    linewidth=0.9,
    color=style.ColorPalette.black,
)
residual_carbon_1s.axhline(
    y=0,
    linestyle='dashed',
    linewidth=1.2,
    color=style.ColorPalette.gray,
)

# 标注碳 1s 谱
center_carbon_carbon_bond = fitted_peak_centers[
    'center_peak_carbon_carbon_bond'
][0]
fitting_carbon_1s.text(
    x=center_carbon_carbon_bond,
    y=0.7,
    s=(
        r'\ce{C-C}'
        '\n'
        rf'\qty{{{center_carbon_carbon_bond:.2f}}}{{\electronvolt}}'
    ),
    fontsize=8,
    transform=fitting_carbon_1s.get_xaxis_transform(),
    horizontalalignment='center',
)

center_carbon_oxygen_single_bond = fitted_peak_centers[
    'center_peak_carbon_oxygen_single_bond'
][0]
fitting_carbon_1s.text(
    x=center_carbon_oxygen_single_bond,
    y=0.4,
    s=(
        r'\ce{C-O}'
        '\n'
        rf'\qty{{{center_carbon_oxygen_single_bond:.2f}}}{{\electronvolt}}'
    ),
    fontsize=8,
    transform=fitting_carbon_1s.get_xaxis_transform(),
    horizontalalignment='center',
)

center_carbon_carboxyl_bond = fitted_peak_centers[
    'center_peak_carbon_carboxyl_bond'
][0]
fitting_carbon_1s.text(
    x=center_carbon_carboxyl_bond,
    y=0.25,
    s=(
        r'\ce{O-C=O}'
        '\n'
        rf'\qty{{{center_carbon_carboxyl_bond:.2f}}}{{\electronvolt}}'
    ),
    fontsize=8,
    transform=fitting_carbon_1s.get_xaxis_transform(),
    horizontalalignment='center',
)

# 绘制钒 2p 谱
figure_vanadium_2p, (fitting_vanadium_2p, residual_vanadium_2p) = (
    matplotlib.pyplot.subplots(
        nrows=2,
        gridspec_kw={'height_ratios': [5, 1], 'hspace': 0},
        sharex=True,
    )
)
fitting_vanadium_2p.set_xlim(left=540, right=510)
fitting_vanadium_2p.set_ylim(
    bottom=0,
    top=spectrum_vanadium_2p['intensity'].max() * 1.5,
)
residual_limit_vanadium_2p = spectrum_vanadium_2p['residual'].abs().max() * 1.2
residual_vanadium_2p.set_ylim(
    bottom=-residual_limit_vanadium_2p,
    top=residual_limit_vanadium_2p,
)
fitting_vanadium_2p.tick_params(
    bottom=False,
    labelbottom=False,
    left=False,
    labelleft=False,
)
residual_vanadium_2p.tick_params(left=False, labelleft=False)
fitting_vanadium_2p.set_ylabel(r'Intensity (\unit{\au})')
residual_vanadium_2p.set_xlabel(r'Binding energy (\unit{\electronvolt})')
residual_vanadium_2p.set_ylabel(r'Residual', fontsize=10)
fitting_vanadium_2p.plot(
    spectrum_vanadium_2p['binding_energy'],
    spectrum_vanadium_2p['intensity'],
    marker='o',
    linestyle='none',
    markersize=3,
    markeredgewidth=0.3,
    markerfacecolor='none',
    markeredgecolor=style.ColorPalette.black,
)
fitting_vanadium_2p.plot(
    spectrum_vanadium_2p['binding_energy'],
    spectrum_vanadium_2p['result'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.black,
)
fitting_vanadium_2p.plot(
    spectrum_vanadium_2p['binding_energy'],
    spectrum_vanadium_2p['component_background'],
    linestyle='solid',
    linewidth=1.5,
    color=style.ColorPalette.black,
)
fitting_vanadium_2p.plot(
    spectrum_vanadium_2p['binding_energy'],
    spectrum_vanadium_2p['component_oxygen_vanadium_bond'],
    linestyle='solid',
    linewidth=1.2,
    color=style.ColorPalette.black,
)
fitting_vanadium_2p.fill_between(
    spectrum_vanadium_2p['binding_energy'],
    spectrum_vanadium_2p['component_background'],
    spectrum_vanadium_2p['component_tetravalent_vanadium'],
    where=(
        spectrum_vanadium_2p['component_tetravalent_vanadium']
        > spectrum_vanadium_2p['component_background']
    ),
    color=style.ColorPalette.blue,
    alpha=0.3,
    edgecolor='none',
)
fitting_vanadium_2p.fill_between(
    spectrum_vanadium_2p['binding_energy'],
    spectrum_vanadium_2p['component_background'],
    spectrum_vanadium_2p['component_pentavalent_vanadium'],
    where=(
        spectrum_vanadium_2p['component_pentavalent_vanadium']
        > spectrum_vanadium_2p['component_background']
    ),
    color=style.ColorPalette.orange,
    alpha=0.3,
    edgecolor='none',
)
fitting_vanadium_2p.plot(
    spectrum_vanadium_2p['binding_energy'],
    spectrum_vanadium_2p['component_pentavalent_vanadium_satellite'],
    linestyle='solid',
    linewidth=1.2,
    color=style.ColorPalette.orange,
)
fitting_vanadium_2p.plot(
    spectrum_vanadium_2p['binding_energy'],
    spectrum_vanadium_2p['component_oxygen_carbon_bond'],
    linestyle='solid',
    linewidth=1.2,
    color=style.ColorPalette.black,
)
residual_vanadium_2p.plot(
    spectrum_vanadium_2p['binding_energy'],
    spectrum_vanadium_2p['residual'],
    linestyle='solid',
    linewidth=0.9,
    color=style.ColorPalette.black,
)
residual_vanadium_2p.axhline(
    y=0,
    linestyle='dashed',
    linewidth=1.2,
    color=style.ColorPalette.gray,
)

# 标注钒 2p 谱
center_oxygen_vanadium_bond = fitted_peak_centers[
    'center_peak_oxygen_vanadium_bond'
][0]
fitting_vanadium_2p.text(
    x=center_oxygen_vanadium_bond,
    y=0.7,
    s=(
        r'\ce{O-V-O}'
        '\n'
        rf'\qty{{{center_oxygen_vanadium_bond:.2f}}}{{\electronvolt}}'
    ),
    fontsize=8,
    transform=fitting_vanadium_2p.get_xaxis_transform(),
    horizontalalignment='center',
)

center_tetravalent_vanadium = fitted_peak_centers[
    'center_peak_tetravalent_vanadium'
][0]
fitting_vanadium_2p.text(
    x=center_tetravalent_vanadium,
    y=0.4,
    s=(
        r'\Vfour~$2\mathrm{p}_{3/2}$'
        '\n'
        rf'\qty{{{center_tetravalent_vanadium:.2f}}}{{\electronvolt}}'
    ),
    fontsize=8,
    transform=fitting_vanadium_2p.get_xaxis_transform(),
    horizontalalignment='center',
    color=style.ColorPalette.blue,
)

center_pentavalent_vanadium_doublet = (
    fitted_peak_centers['center_peak_pentavalent_vanadium'][0] + 7.33
)
fitting_vanadium_2p.text(
    x=center_pentavalent_vanadium_doublet,
    y=0.3,
    s=(
        r'\Vfive~$2\mathrm{p}_{1/2}$'
        '\n'
        rf'\qty{{{center_pentavalent_vanadium_doublet:.2f}}}{{\electronvolt}}'
    ),
    fontsize=8,
    transform=fitting_vanadium_2p.get_xaxis_transform(),
    horizontalalignment='center',
    color=style.ColorPalette.orange,
)

# 保存图像
figure_carbon_1s.savefig('figure_carbon_1s.pdf')
figure_vanadium_2p.savefig('figure_vanadium_2p.pdf')
matplotlib.pyplot.show()
