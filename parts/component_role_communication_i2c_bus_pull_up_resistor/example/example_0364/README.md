<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit LSM9 DS0 PCB

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0364 · bd401d

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_lsm9_ds0_pcb_adafruit_lsm9_ds0_pcb_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_lsm9_ds0_pcb_adafruit_lsm9_ds0_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SDA_3V, 2 → VDD | Direct pull-up to VDD | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0049/README.md) |
| R2 | 10K | 1 → SDA_5V, 2 → VIN | Direct pull-up to VIN | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0049/README.md) |
| R3 | 10K | 1 → SCL_3V, 2 → VDD | Direct pull-up to VDD | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0050/README.md) |
| R4 | 10K | 1 → SCL_5V, 2 → VIN | Direct pull-up to VIN | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0050/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
