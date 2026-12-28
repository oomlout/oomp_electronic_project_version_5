<!-- atlas-category:start -->
# I²C bus pull-up resistor · picodvi

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0028 · 0d6455

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_pico_dvi_picodvi_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_pico_dvi_picodvi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 2k2 | 1 → VBUS, 2 → /uC_DVI_SCL | Direct pull-up to VBUS | [B32](../../../functional_block_communication_i2c_pullup/example/example_0003/README.md) |
| R9 | 2k2 | 1 → VBUS, 2 → /uC_DVI_SDA | Direct pull-up to VBUS | [B33](../../../functional_block_communication_i2c_pullup/example/example_0004/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
