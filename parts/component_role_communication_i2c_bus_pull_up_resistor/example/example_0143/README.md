<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Feather RP2040 DVI

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0143 · 4cf6f1

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_dvi_pcb_adafruit_feather_rp2040_dvi_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_dvi_pcb_adafruit_feather_rp2040_dvi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R20 | 10K | 1 → SCL, 2 → +3V3 | Direct pull-up to +3V3 | [B8](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0017/README.md) |
| R21 | 10K | 1 → SDA, 2 → +3V3 | Direct pull-up to +3V3 | [B8](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0017/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
