#!/usr/bin/env -S nix develop ./data_processing --command python3
import sys

import pandas


# 加载数据
file_paths_experimental = [sys.argv[1], sys.argv[1], sys.argv[1]]
electrode_area = 1.767
data_frames_processed = []
for curve_index, file_path_experimental in enumerate(
    file_paths_experimental,
    start=1,
):
    data_frame_experimental = pandas.read_csv(
        file_path_experimental,
        header=None,
        skiprows=1,
        sep=',',
        encoding='gbk',
    )
    array_experimental = data_frame_experimental.to_numpy()
    data_frame_curve = pandas.DataFrame(
        {
            f'test_time_{curve_index}': array_experimental[:, 0] / 3600,
            f'voltage_{curve_index}': array_experimental[:, 3],
            f'areal_capacity_{curve_index}': (
                array_experimental[:, 2] / electrode_area
            ),
        }
    )
    data_frames_processed.append(data_frame_curve)

# 保存数据
data_frame_charge_discharge = pandas.concat(
    data_frames_processed,
    axis=1,
)
data_frame_charge_discharge.to_csv(
    'experimental_galvanostatic_charge_discharge.csv',
    index=False,
)
