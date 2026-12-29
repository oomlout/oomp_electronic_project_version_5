<!-- atlas-category:start -->
# Reset bias resistor · Adafruit BNO055 STEMMA QT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0212 · 96da05

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 10K | 1 → 3.3V, 2 → NRESET_3V | Reset connected to 3.3V | [B17](../../../functional_block_programming_reset_bias/example/example_0042/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
