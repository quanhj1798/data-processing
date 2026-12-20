#!/usr/bin/env -S nix develop ./data_processing --command python3
import sys

import pandas


# 加载数据
file_paths_experimental = [sys.argv[1], sys.argv[1], sys.argv[1]]
start_row_index = 10
end_row_index = 50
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
    array_sliced = array_experimental[start_row_index:end_row_index]
    data_frame_curve = pandas.DataFrame(
        {
            f'voltage_{curve_index}': array_sliced[:, 0],
            f'current_{curve_index}': array_sliced[:, 1] * 1000,
        }
    )
    data_frames_processed.append(data_frame_curve)

# 保存数据
data_frame_cyclic_voltammetry = pandas.concat(
    data_frames_processed,
    axis=1,
)
data_frame_cyclic_voltammetry.to_csv(
    'experimental_cyclic_voltammetry.csv',
    index=False,
)
