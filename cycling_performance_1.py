#!/usr/bin/env -S nix develop ./data_processing --command python3
import sys

import pandas


# 加载数据
file_path_experimental = sys.argv[1]
electrode_area = 1.767
data_frame_experimental = pandas.read_csv(
    file_path_experimental,
    header=None,
    skiprows=1,
    sep=',',
    encoding='gbk',
)
array_experimental = data_frame_experimental.to_numpy()

# 保存数据
cycling_performance = {
    'cycle_number': array_experimental[:, 0] - 1,
    'areal_charge_capacity': array_experimental[:, 1] / electrode_area,
    'areal_discharge_capacity': array_experimental[:, 2] / electrode_area,
    'coulombic_efficiency': array_experimental[:, 3],
}
data_frame_cycling_performance = pandas.DataFrame(cycling_performance)
data_frame_cycling_performance.to_csv('cycling_performance.csv', index=False)
