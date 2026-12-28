<!-- atlas-category:start -->
# Reset bias resistor · Adafruit BNO055 and BMP280 BFF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0338 · f03a49

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0308/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10K | 1 → 3.3V, 2 → BNO_RST | Reset connected to 3.3V | [B7](../../../functional_block_analog_rail_bias/example/example_0659/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
