<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit DS3231 STEMMA QT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0137 · 4afe56

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ds3231_precision_rtc_breakout_pcb_adafruit_ds3231_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_realtime_clock_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ds3231_precision_rtc_breakout_pcb_adafruit_ds3231_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → SCL, 2 → VCC | Direct pull-up to VCC | [B3](../../../functional_block_communication_i2c_pullups/example/example_0025/README.md) |
| R2 | 10k | 1 → SDA, 2 → VCC | Direct pull-up to VCC | [B3](../../../functional_block_communication_i2c_pullups/example/example_0025/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
