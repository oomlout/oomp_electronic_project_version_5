<!-- atlas-category:start -->
# Address strap · Qwiic MLX90393 Magnetometer

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0035 · 408fd1

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_magnetometer_mlx90393_qwiic_mlx90393_magnetometer_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_field/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_magnetometer_mlx90393_qwiic_mlx90393_magnetometer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ3 | JUMPER-SMT_3_1-NC_TRACE_SILK | 1 → 3.3V, 2 → A0, 3 → GND | Address selector candidate. Verify input function and jumper state | [B5](../../../functional_block_configuration_address/example/example_0170/README.md) |
| SJ4 | JUMPER-SMT_3_1-NC_TRACE_SILK | 1 → 3.3V, 2 → A1, 3 → GND | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0171/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
