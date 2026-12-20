#!/usr/bin/env -S nix develop ./data_processing --command python3
import sys

import numpy
import pandas


def extract_titration_overpotential(current, capacity, voltage):
    array_mask_pulsing = numpy.abs(current) > 1e-6
    array_state_changes = numpy.diff(array_mask_pulsing.astype(int))
    array_indices_pulse_end = numpy.where(array_state_changes == -1)[0]
    array_indices_rest_end = numpy.where(array_state_changes == 1)[0]
    capacities_extracted = []
    overpotentials_extracted = []
    for index_pulse_end in array_indices_pulse_end:
        array_indices_subsequent_rest = array_indices_rest_end[
            array_indices_rest_end > index_pulse_end
        ]
        if len(array_indices_subsequent_rest) > 0:
            index_rest_end = array_indices_subsequent_rest[0]
        else:
            index_rest_end = len(current) - 1
        overpotential = abs(
            voltage[index_pulse_end] - voltage[index_rest_end]
        ) * 1000
        capacities_extracted.append(capacity[index_pulse_end])
        overpotentials_extracted.append(overpotential)
    return (
        numpy.array(capacities_extracted),
        numpy.array(overpotentials_extracted),
    )


# 加载与处理数据
file_paths_experimental = [sys.argv[1], sys.argv[1], sys.argv[1]]
active_material_masses = [1.0, 1.0, 1.0]
data_frames_processed = []
for curve_index, (file_path_experimental, active_material_mass) in enumerate(
    zip(file_paths_experimental, active_material_masses),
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
    array_specific_capacity, array_overpotential = (
        extract_titration_overpotential(
            array_experimental[:, 1],
            array_experimental[:, 2] / active_material_mass,
            array_experimental[:, 3],
        )
    )
    array_specific_capacity = array_specific_capacity[1:]
    array_overpotential = array_overpotential[1:]
    array_indices_capacity_drop = numpy.where(
        numpy.diff(array_specific_capacity) < 0
    )[0]
    if len(array_indices_capacity_drop) > 0:
        index_capacity_drop = array_indices_capacity_drop[0] + 1
        array_specific_capacity[index_capacity_drop:] = (
            array_specific_capacity[index_capacity_drop:]
            + array_specific_capacity[index_capacity_drop - 1]
        )
    data_frame_curve = pandas.DataFrame(
        {
            f'specific_capacity_{curve_index}': array_specific_capacity,
            f'overpotential_{curve_index}': array_overpotential,
        }
    )
    data_frames_processed.append(data_frame_curve)

# 保存数据
data_frame_intermittent_titration = pandas.concat(
    data_frames_processed,
    axis=1,
)
data_frame_intermittent_titration.to_csv(
    'experimental_galvanostatic_intermittent_titration.csv',
    index=False,
)
