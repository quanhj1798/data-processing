#!/usr/bin/env -S nix develop ./data_processing --command python3
import sys

import pandas


# 加载数据
file_paths_experimental = [sys.argv[1], sys.argv[1], sys.argv[1]]
data_frames_processed = []
for curve_index, file_path_experimental in enumerate(
    file_paths_experimental,
    start=1,
):
    data_frame_experimental = pandas.read_csv(
        file_path_experimental,
        header=None,
        skiprows=31,
        sep=',',
    )
    array_experimental = data_frame_experimental.to_numpy()
    data_frame_curve = pandas.DataFrame(
        {
            f'voltage_{curve_index}': array_experimental[:, 0],
            f'current_{curve_index}': array_experimental[:, 1] * 1000,
        }
    )
    data_frames_processed.append(data_frame_curve)

# 保存数据
data_frame_linear_sweep_voltammetry = pandas.concat(
    data_frames_processed,
    axis=1,
)
data_frame_linear_sweep_voltammetry.to_csv(
    'experimental_linear_sweep_voltammetry.csv',
    index=False,
)
