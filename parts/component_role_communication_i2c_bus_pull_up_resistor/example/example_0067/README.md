<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit PCF8523 RTC SOIC 8

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0067 · 2400cf

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafruit_pcf8523_rtc_soic_8_current/README.md) · [Board pattern](../../../board_pattern_clock_realtime_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafruit_pcf8523_rtc_soic_8_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SDA, 2 → Net-(R1-Pad2) | Optional via SJ2 to VCC. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0011/README.md) |
| R2 | 10K | 1 → Net-(R2-Pad1), 2 → SCL | Optional via SJ1 to VCC. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0011/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
