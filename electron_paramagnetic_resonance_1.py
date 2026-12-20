#!/usr/bin/env -S nix develop ./data_processing --command python3
import sys

import numpy
import pandas


# 加载数据
file_paths_experimental = [sys.argv[1], sys.argv[1], sys.argv[1]]
arrays_experimental = []
for file_path_experimental in file_paths_experimental:
    data_frame_experimental = pandas.read_csv(
        file_path_experimental,
        header=None,
        skiprows=79,
    )
    arrays_experimental.append(data_frame_experimental.to_numpy())

# 保存数据
magnetic_field = numpy.linspace(0, 800, len(arrays_experimental[0]))
experimental_resonance_spectra = {
    'magnetic_field': magnetic_field,
    'intensity_1': arrays_experimental[0][:, 0],
    'intensity_2': arrays_experimental[1][:, 0],
    'intensity_3': arrays_experimental[2][:, 0],
}
data_frame_experimental_resonance_spectra = pandas.DataFrame(
    experimental_resonance_spectra
)
data_frame_experimental_resonance_spectra.to_csv(
    'experimental_electron_paramagnetic_resonance.csv',
    index=False,
)
