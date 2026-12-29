<!-- atlas-category:start -->
# I²C · Adafruit MLX90393 Wide Range Magnetometer

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0564 · 8c38e5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_wide_range_magnetometer_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_field/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_wide_range_magnetometer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 19.05 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | H8 | 4 → SCL, 5 → SDA | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_0698/README.md) |
| Q1 | BSS138 | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| R1 | 10K | 1 → SDA_3V, 2 → SCL, 3 → SCL_3V, 4 → SDA | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0160/README.md) |
| U1 | MLX90393 | 3 → SCL_3V, 5 → SDA_3V | Signal names on the same device | [B5](../../../functional_block_sensor_magnetic_mlx90393/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit MLX90393 Wide Range Magnetometer](summary.svg)](summary.svg)
<!-- atlas-category:end -->
