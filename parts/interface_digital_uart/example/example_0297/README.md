<!-- atlas-category:start -->
# UART · Logic Level Converter

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0297 · 8acd85

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_logic_level_converter_logic_level_converter_current/README.md) · [Board pattern](../../../board_pattern_interface_level_translation/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_logic_level_converter_logic_level_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 15.24 × 12.7 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | M06SIP | 1 → TX2_LV, 2 → RX2_LV, 5 → RX_LV, 6 → TX_LV | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_2283/README.md) |
| JP2 | M06SIP | 1 → TX_HV, 2 → RX_HV, 5 → RX2_HV, 6 → TX2_HV | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_2284/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Logic Level Converter](summary.svg)](summary.svg)
<!-- atlas-category:end -->
