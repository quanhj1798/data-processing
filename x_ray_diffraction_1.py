#!/usr/bin/env -S nix develop ./data_processing --command python3
import sys

import pandas
import pymatgen.analysis.diffraction.xrd
import pymatgen.io.cif


# 加载数据
file_path_calculated = sys.argv[1]
structure = pymatgen.io.cif.CifParser(
    file_path_calculated
).parse_structures(primitive=True)[0]
calculated_diffraction_peaks = pymatgen.analysis.diffraction.xrd.XRDCalculator(
    wavelength='CuKa'
).get_pattern(structure)

file_paths_experimental = [sys.argv[2], sys.argv[2], sys.argv[2]]
arrays_experimental = []
for file_path_experimental in file_paths_experimental:
    data_frame_experimental = pandas.read_csv(
        file_path_experimental,
        header=None,
        skiprows=2,
        sep=r'\s+',
    )
    arrays_experimental.append(data_frame_experimental.to_numpy())

# 保存数据
theoretical_diffraction_peaks = {
    '2theta': calculated_diffraction_peaks.x,
    'intensity': calculated_diffraction_peaks.y,
}
data_frame_theoretical_diffraction_peaks = pandas.DataFrame(
    theoretical_diffraction_peaks
)
data_frame_theoretical_diffraction_peaks.to_csv(
    'theoretical_diffraction_peaks.csv',
    index=False,
)

experimental_diffraction_peaks = {
    '2theta': arrays_experimental[0][:, 0],
    'intensity_1': arrays_experimental[0][:, 1],
    'intensity_2': arrays_experimental[1][:, 1],
    'intensity_3': arrays_experimental[2][:, 1],
}
data_frame_experimental_diffraction_peaks = pandas.DataFrame(
    experimental_diffraction_peaks
)
data_frame_experimental_diffraction_peaks.to_csv(
    'experimental_diffraction_peaks.csv',
    index=False,
)
