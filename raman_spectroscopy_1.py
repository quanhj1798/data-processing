#!/usr/bin/env -S nix develop ./data_processing --command python3
import sys

import pandas


# 加载数据
file_paths_experimental = [sys.argv[1], sys.argv[1], sys.argv[1]]
arrays_experimental = []
for file_path_experimental in file_paths_experimental:
    data_frame_experimental = pandas.read_csv(
        file_path_experimental,
        header=None,
        skiprows=1,
        sep=r'\s+',
    )
    arrays_experimental.append(data_frame_experimental.to_numpy())

# 保存数据
experimental_raman_spectra = {
    'raman_shift': arrays_experimental[0][:, 0],
    'intensity_1': arrays_experimental[0][:, 1],
    'intensity_2': arrays_experimental[1][:, 1],
    'intensity_3': arrays_experimental[2][:, 1],
}
data_frame_experimental_raman_spectra = pandas.DataFrame(
    experimental_raman_spectra
)
data_frame_experimental_raman_spectra.to_csv(
    'experimental_raman_spectra.csv',
    index=False,
)
