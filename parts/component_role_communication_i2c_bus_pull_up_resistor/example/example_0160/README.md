<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit tftcaptouchshield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0160 · 578811

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tftcaptouchshield_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tftcaptouchshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 10K | 1 → SCL, 2 → VCCIO | Direct pull-up to VCCIO | [B7](../../../functional_block_analog_resistor/example/example_0150/README.md) |
| R14 | 10K | 1 → VCCIO, 2 → SDA | Direct pull-up to VCCIO | [B8](../../../functional_block_analog_resistor/example/example_0151/README.md) |
| R15 | 10K | 1 → 3.3V, 2 → SDA_3V | Direct pull-up to 3.3V | [B5](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0019/README.md) |
| R16 | 10K | 1 → SCL_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B4](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0018/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
