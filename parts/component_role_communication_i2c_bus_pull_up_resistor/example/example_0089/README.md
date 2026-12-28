<!-- atlas-category:start -->
# I²C bus pull-up resistor · Monochron Ratt

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0089 · 31474c

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 2.2k | 1 → SDA, 2 → VCC | Direct pull-up to VCC | [B2](../../../functional_block_communication_i2c_pullups/example/example_0013/README.md) |
| R9 | 2.2k | 1 → VCC, 2 → SCL | Direct pull-up to VCC | [B2](../../../functional_block_communication_i2c_pullups/example/example_0013/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
