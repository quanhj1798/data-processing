#!/usr/bin/env -S nix develop ./data_processing --command python3
import sys

import lmfit
import lmfitxps.models
import numpy
import pandas


# 加载数据
file_path = sys.argv[1]
data_frames = pandas.read_excel(
    file_path,
    sheet_name=['C1s Scan', 'V2p Scan'],
    header=None,
    skiprows=16,
)
data_frame_carbon_1s = data_frames['C1s Scan']
data_frame_vanadium_2p = data_frames['V2p Scan']
array_carbon_1s = data_frame_carbon_1s.iloc[:, [0, 2]].to_numpy()
array_vanadium_2p = data_frame_vanadium_2p.iloc[:, [0, 2]].to_numpy()
binding_energy_carbon_1s = array_carbon_1s[:, 0]
binding_energy_vanadium_2p = array_vanadium_2p[:, 0]
intensity_carbon_1s = array_carbon_1s[:, 1]
intensity_vanadium_2p = array_vanadium_2p[:, 1]

# 拟合碳 1s 谱
model_carbon_1s = (
    lmfitxps.models.ShirleyBG(
        prefix='background_carbon_1s_',
        independent_vars=['y'],
    )
    + lmfitxps.models.ConvGaussianDoniachSinglett(
        prefix='peak_carbon_carbon_bond_',
        independent_vars=['x'],
    )
    + lmfitxps.models.ConvGaussianDoniachSinglett(
        prefix='peak_carbon_oxygen_single_bond_',
        independent_vars=['x'],
    )
    + lmfitxps.models.ConvGaussianDoniachSinglett(
        prefix='peak_carbon_carboxyl_bond_',
        independent_vars=['x'],
    )
)
parameters_carbon_1s = lmfit.Parameters()
parameters_carbon_1s.add('background_carbon_1s_k', value=0.002)
parameters_carbon_1s.add(
    'background_carbon_1s_const',
    value=numpy.min(intensity_carbon_1s) * 0.8,
    min=0,
)
parameters_carbon_1s.add(
    'peak_carbon_carbon_bond_center',
    value=284.8,
    min=284.0,
    max=285.6,
)
parameters_carbon_1s.add(
    'peak_carbon_carbon_bond_amplitude',
    value=numpy.max(intensity_carbon_1s),
    min=0,
)
parameters_carbon_1s.add('peak_carbon_carbon_bond_gamma', value=0, vary=False)
parameters_carbon_1s.add(
    'peak_carbon_carbon_bond_sigma',
    value=0.2,
    min=0.1,
    max=0.3,
)
parameters_carbon_1s.add(
    'peak_carbon_carbon_bond_gaussian_sigma',
    value=0.5,
    min=0.2,
    max=0.8,
)
parameters_carbon_1s.add(
    'peak_carbon_oxygen_single_bond_center_factor',
    value=1.5,
    min=1.3,
    max=1.7,
)
parameters_carbon_1s.add(
    'peak_carbon_oxygen_single_bond_center',
    expr=(
        'peak_carbon_carbon_bond_center + '
        'peak_carbon_oxygen_single_bond_center_factor'
    ),
)
parameters_carbon_1s.add(
    'peak_carbon_oxygen_single_bond_amplitude',
    value=1000,
    min=0,
)
parameters_carbon_1s.add(
    'peak_carbon_oxygen_single_bond_gamma',
    expr='peak_carbon_carbon_bond_gamma',
)
parameters_carbon_1s.add(
    'peak_carbon_oxygen_single_bond_sigma',
    expr='peak_carbon_carbon_bond_sigma',
)
parameters_carbon_1s.add(
    'peak_carbon_oxygen_single_bond_gaussian_sigma',
    expr='peak_carbon_carbon_bond_gaussian_sigma',
)
parameters_carbon_1s.add(
    'peak_carbon_carboxyl_bond_center_factor',
    value=3.9,
    min=3.7,
    max=4.1,
)
parameters_carbon_1s.add(
    'peak_carbon_carboxyl_bond_center',
    expr=(
        'peak_carbon_carbon_bond_center + '
        'peak_carbon_carboxyl_bond_center_factor'
    ),
)
parameters_carbon_1s.add(
    'peak_carbon_carboxyl_bond_amplitude',
    value=1000,
    min=0,
)
parameters_carbon_1s.add(
    'peak_carbon_carboxyl_bond_gamma',
    expr='peak_carbon_carbon_bond_gamma',
)
parameters_carbon_1s.add(
    'peak_carbon_carboxyl_bond_sigma',
    expr='peak_carbon_carbon_bond_sigma',
)
parameters_carbon_1s.add(
    'peak_carbon_carboxyl_bond_gaussian_sigma',
    expr='peak_carbon_carbon_bond_gaussian_sigma',
)
result_carbon_1s = model_carbon_1s.fit(
    intensity_carbon_1s,
    parameters_carbon_1s,
    y=intensity_carbon_1s,
    x=binding_energy_carbon_1s,
    weights=1 / numpy.sqrt(numpy.maximum(intensity_carbon_1s, 1)),
)
residual_carbon_1s = result_carbon_1s.residual
components_carbon_1s = result_carbon_1s.eval_components(
    y=intensity_carbon_1s,
    x=binding_energy_carbon_1s,
)

# 拟合钒 2p 谱
binding_energy_vanadium_2p = binding_energy_vanadium_2p + (
    284.8 - result_carbon_1s.params['peak_carbon_carbon_bond_center'].value
)
sigma_carbon_carbon_bond = result_carbon_1s.params[
    'peak_carbon_carbon_bond_sigma'
].value
gaussian_sigma_carbon_carbon_bond = result_carbon_1s.params[
    'peak_carbon_carbon_bond_gaussian_sigma'
].value
amplitude_carbon_oxygen_single_bond = result_carbon_1s.params[
    'peak_carbon_oxygen_single_bond_amplitude'
].value
amplitude_carbon_carboxyl_bond = result_carbon_1s.params[
    'peak_carbon_carboxyl_bond_amplitude'
].value
baseline_vanadium_2p = numpy.max(
    intensity_vanadium_2p[
        numpy.where(
            (binding_energy_vanadium_2p >= 515)
            & (binding_energy_vanadium_2p <= 520)
        )[0]
    ]
)
model_vanadium_2p = (
    lmfitxps.models.TougaardBG(
        prefix='background_vanadium_2p_',
        independent_vars=['y', 'x'],
    )
    + lmfitxps.models.ConvGaussianDoniachSinglett(
        prefix='peak_oxygen_vanadium_bond_',
        independent_vars=['x'],
    )
    + lmfitxps.models.ConvGaussianDoniachDublett(
        prefix='peak_tetravalent_vanadium_',
        independent_vars=['x'],
    )
    + lmfitxps.models.ConvGaussianDoniachDublett(
        prefix='peak_pentavalent_vanadium_',
        independent_vars=['x'],
    )
    + lmfitxps.models.ConvGaussianDoniachSinglett(
        prefix='peak_pentavalent_vanadium_satellite_',
        independent_vars=['x'],
    )
    + lmfitxps.models.ConvGaussianDoniachSinglett(
        prefix='peak_oxygen_carboxyl_bond_',
        independent_vars=['x'],
    )
    + lmfitxps.models.ConvGaussianDoniachSinglett(
        prefix='peak_oxygen_carbon_single_bond_',
        independent_vars=['x'],
    )
)
parameters_vanadium_2p = lmfit.Parameters()
parameters_vanadium_2p.add('background_vanadium_2p_B', value=82.7)
parameters_vanadium_2p.add(
    'background_vanadium_2p_C',
    value=182.9,
    vary=False,
)
parameters_vanadium_2p.add(
    'background_vanadium_2p_C_d',
    value=0.544,
    vary=False,
)
parameters_vanadium_2p.add('background_vanadium_2p_D', value=70.6, vary=False)
parameters_vanadium_2p.add(
    'background_vanadium_2p_extend',
    value=30,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_oxygen_vanadium_bond_center',
    value=530,
    min=529.5,
    max=530.5,
)
parameters_vanadium_2p.add(
    'peak_oxygen_vanadium_bond_amplitude',
    value=numpy.max(intensity_vanadium_2p) * 0.8,
    min=0,
)
parameters_vanadium_2p.add(
    'peak_oxygen_vanadium_bond_gamma',
    value=0,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_oxygen_vanadium_bond_sigma',
    value=0.2,
    min=0.1,
    max=0.3,
)
parameters_vanadium_2p.add(
    'peak_oxygen_vanadium_bond_gaussian_sigma',
    value=0.35,
    min=0.2,
    max=gaussian_sigma_carbon_carbon_bond,
)
parameters_vanadium_2p.add(
    'peak_tetravalent_vanadium_center_factor',
    value=14.16,
    min=13.96,
    max=14.36,
)
parameters_vanadium_2p.add(
    'peak_tetravalent_vanadium_center',
    expr=(
        'peak_oxygen_vanadium_bond_center - '
        'peak_tetravalent_vanadium_center_factor'
    ),
)
parameters_vanadium_2p.add(
    'peak_tetravalent_vanadium_amplitude',
    value=baseline_vanadium_2p * 0.5,
    min=0,
)
parameters_vanadium_2p.add(
    'peak_tetravalent_vanadium_soc',
    value=7.33,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_tetravalent_vanadium_fct_coster_kronig',
    value=1.4,
    min=1.05,
    max=1.5,
)
parameters_vanadium_2p.add(
    'peak_tetravalent_vanadium_height_ratio',
    expr='0.5 / peak_tetravalent_vanadium_fct_coster_kronig',
)
parameters_vanadium_2p.add(
    'peak_tetravalent_vanadium_gamma',
    value=0,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_tetravalent_vanadium_sigma',
    value=0.4,
    min=sigma_carbon_carbon_bond,
    max=0.6,
)
parameters_vanadium_2p.add(
    'peak_tetravalent_vanadium_gaussian_sigma',
    value=0.4,
    min=0.2,
    max=gaussian_sigma_carbon_carbon_bond,
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_center_factor',
    value=12.8,
    min=12.7,
    max=12.9,
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_center',
    expr=(
        'peak_oxygen_vanadium_bond_center - '
        'peak_pentavalent_vanadium_center_factor'
    ),
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_amplitude',
    value=baseline_vanadium_2p * 0.5,
    min=0,
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_soc',
    value=7.33,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_fct_coster_kronig',
    expr='peak_tetravalent_vanadium_fct_coster_kronig - 0.05',
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_height_ratio',
    expr='0.5 / peak_pentavalent_vanadium_fct_coster_kronig',
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_gamma',
    value=0,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_sigma',
    value=0.3,
    min=sigma_carbon_carbon_bond,
    max=0.5,
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_gaussian_sigma',
    value=0.45,
    min=0.2,
    max=gaussian_sigma_carbon_carbon_bond,
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_satellite_center',
    expr='peak_pentavalent_vanadium_center + 13.7',
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_satellite_amplitude',
    expr='peak_pentavalent_vanadium_amplitude * 0.1',
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_satellite_gamma',
    value=0,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_satellite_sigma',
    value=0.1,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_pentavalent_vanadium_satellite_gaussian_sigma',
    value=0.3,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_oxygen_carboxyl_bond_center',
    value=532,
    min=531.5,
    max=532.5,
)
parameters_vanadium_2p.add(
    'peak_oxygen_carboxyl_bond_amplitude',
    value=amplitude_carbon_carboxyl_bond * 2.93 * 2,
    min=amplitude_carbon_carboxyl_bond * 2.93 * 2 * 0.5,
)
parameters_vanadium_2p.add(
    'peak_oxygen_carboxyl_bond_gamma',
    value=0,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_oxygen_carboxyl_bond_sigma',
    value=0.2,
    min=0.1,
    max=0.3,
)
parameters_vanadium_2p.add(
    'peak_oxygen_carboxyl_bond_gaussian_sigma',
    value=gaussian_sigma_carbon_carbon_bond,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_oxygen_carbon_single_bond_center',
    value=533,
    min=532.5,
    max=533.5,
)
parameters_vanadium_2p.add(
    'peak_oxygen_carbon_single_bond_amplitude',
    value=amplitude_carbon_oxygen_single_bond * 2.93,
    min=amplitude_carbon_oxygen_single_bond * 2.93 * 0.5,
)
parameters_vanadium_2p.add(
    'peak_oxygen_carbon_single_bond_gamma',
    value=0,
    vary=False,
)
parameters_vanadium_2p.add(
    'peak_oxygen_carbon_single_bond_sigma',
    value=0.2,
    min=0.1,
    max=0.3,
)
parameters_vanadium_2p.add(
    'peak_oxygen_carbon_single_bond_gaussian_sigma',
    value=gaussian_sigma_carbon_carbon_bond,
    vary=False,
)
result_vanadium_2p = model_vanadium_2p.fit(
    intensity_vanadium_2p,
    parameters_vanadium_2p,
    y=intensity_vanadium_2p,
    x=binding_energy_vanadium_2p,
    weights=1 / numpy.sqrt(numpy.maximum(intensity_vanadium_2p, 1)),
)
residual_vanadium_2p = result_vanadium_2p.residual
components_vanadium_2p = result_vanadium_2p.eval_components(
    y=intensity_vanadium_2p,
    x=binding_energy_vanadium_2p,
)
lmfit.report_fit(result_vanadium_2p)

# 保存数据
fitted_photoelectron_spectrum_carbon_1s = {
    'binding_energy': binding_energy_carbon_1s,
    'intensity': intensity_carbon_1s,
    'result': result_carbon_1s.best_fit,
    'residual': residual_carbon_1s,
    'component_background': components_carbon_1s['background_carbon_1s_'],
    'component_carbon_carbon_bond': (
        components_carbon_1s['peak_carbon_carbon_bond_']
        + components_carbon_1s['background_carbon_1s_']
    ),
    'component_carbon_oxygen_single_bond': (
        components_carbon_1s['peak_carbon_oxygen_single_bond_']
        + components_carbon_1s['background_carbon_1s_']
    ),
    'component_carbon_carboxyl_bond': (
        components_carbon_1s['peak_carbon_carboxyl_bond_']
        + components_carbon_1s['background_carbon_1s_']
    ),
}
data_frame_fitted_photoelectron_spectrum_carbon_1s = pandas.DataFrame(
    fitted_photoelectron_spectrum_carbon_1s
)
data_frame_fitted_photoelectron_spectrum_carbon_1s.to_csv(
    'fitted_photoelectron_spectrum_carbon_1s.csv',
    index=False,
)

fitted_photoelectron_spectrum_vanadium_2p = {
    'binding_energy': binding_energy_vanadium_2p,
    'intensity': intensity_vanadium_2p,
    'result': result_vanadium_2p.best_fit,
    'residual': residual_vanadium_2p,
    'component_background': components_vanadium_2p['background_vanadium_2p_'],
    'component_oxygen_vanadium_bond': (
        components_vanadium_2p['peak_oxygen_vanadium_bond_']
        + components_vanadium_2p['background_vanadium_2p_']
    ),
    'component_tetravalent_vanadium': (
        components_vanadium_2p['peak_tetravalent_vanadium_']
        + components_vanadium_2p['background_vanadium_2p_']
    ),
    'component_pentavalent_vanadium': (
        components_vanadium_2p['peak_pentavalent_vanadium_']
        + components_vanadium_2p['background_vanadium_2p_']
    ),
    'component_pentavalent_vanadium_satellite': (
        components_vanadium_2p['peak_pentavalent_vanadium_satellite_']
        + components_vanadium_2p['background_vanadium_2p_']
    ),
    'component_oxygen_carbon_bond': (
        components_vanadium_2p['peak_oxygen_carbon_single_bond_']
        + components_vanadium_2p['peak_oxygen_carboxyl_bond_']
        + components_vanadium_2p['background_vanadium_2p_']
    ),
}
data_frame_fitted_photoelectron_spectrum_vanadium_2p = pandas.DataFrame(
    fitted_photoelectron_spectrum_vanadium_2p
)
data_frame_fitted_photoelectron_spectrum_vanadium_2p.to_csv(
    'fitted_photoelectron_spectrum_vanadium_2p.csv',
    index=False,
)

fitted_peak_centers = {
    'center_peak_carbon_carbon_bond': (
        result_carbon_1s.params['peak_carbon_carbon_bond_center'].value
    ),
    'center_peak_carbon_oxygen_single_bond': (
        result_carbon_1s.params['peak_carbon_oxygen_single_bond_center'].value
    ),
    'center_peak_carbon_carboxyl_bond': (
        result_carbon_1s.params['peak_carbon_carboxyl_bond_center'].value
    ),
    'center_peak_oxygen_vanadium_bond': (
        result_vanadium_2p.params['peak_oxygen_vanadium_bond_center'].value
    ),
    'center_peak_tetravalent_vanadium': (
        result_vanadium_2p.params['peak_tetravalent_vanadium_center'].value
    ),
    'center_peak_pentavalent_vanadium': (
        result_vanadium_2p.params['peak_pentavalent_vanadium_center'].value
    ),
    'center_peak_pentavalent_vanadium_satellite': (
        result_vanadium_2p.params[
            'peak_pentavalent_vanadium_satellite_center'
        ].value
    ),
}
data_frame_fitted_peak_centers = pandas.DataFrame([fitted_peak_centers])
data_frame_fitted_peak_centers.to_csv(
    'fitted_peak_centers.csv',
    index=False,
)
