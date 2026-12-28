<!-- atlas-category:start -->
# I²C bus pull-up resistor · ADC Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0256 · 89d6be

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_edison_adc_block_adc_block_current/README.md) · [Board pattern](../../../board_pattern_data_conversion_adc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_adc_block_adc_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → HV_SDA, 2 → VSYS | Direct pull-up to VSYS | [B2](../../../functional_block_level_translation_integrated_pca9306/example/example_0006/README.md) |
| R2 | 10K | 1 → HV_SCL, 2 → VSYS | Direct pull-up to VSYS | [B2](../../../functional_block_level_translation_integrated_pca9306/example/example_0006/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
