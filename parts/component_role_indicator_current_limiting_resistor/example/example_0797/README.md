<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit AS5600 Magnetic Angle Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0797 · f6ed41

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_as5600_magnetic_angle_sensor_pcb_adafruit_as5600_magnetic_angle_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0317/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_as5600_magnetic_angle_sensor_pcb_adafruit_as5600_magnetic_angle_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → Net-(D1-PadA), 2 → Net-(LED0-Pad1) | Only D1 and R1 share Net-(D1-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0132/README.md) |
| R1 | 10K | 1 → Net-(D1-PadA), 2 → Net-(LED0-Pad1) | Only LED0 and R1 share Net-(LED0-Pad1) | [B3](../../../functional_block_indicator_status_power/example/example_0132/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
