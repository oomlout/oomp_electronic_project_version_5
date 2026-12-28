<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit MAX9744

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0341 · b32588

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0035/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SDA_3V3, 2 → 3.3V | Direct pull-up to 3.3V | [B8](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0045/README.md) |
| R3 | 10K | 1 → SCL_3V3, 2 → 3.3V | Direct pull-up to 3.3V | [B9](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0046/README.md) |
| R4 | 10K | 1 → SDA_5V0, 2 → VDDIO | Direct pull-up to VDDIO | [B8](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0045/README.md) |
| R5 | 10K | 1 → SCL_5V0, 2 → VDDIO | Direct pull-up to VDDIO | [B9](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0046/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
