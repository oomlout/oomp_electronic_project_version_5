<!-- atlas-category:start -->
# USB data · Spark Fun Pro Micro

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0226 · 9e3c8c

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | USB_C5 | A6 → DP_HV, A7 → D-_HV, B6 → DP_HV, B7 → D-_HV | Signal names on the same connector | [B18](../../../functional_block_connector_usb/example/example_0307/README.md) |
| JP14 | USB_SOLDER_PADS | D+ → DP_HV, D- → D-_HV | Signal names on the same connector | [B16](../../../functional_block_connector_contact/example/example_0351/README.md) |
| U3 | 32U4 | 3 → D-, 4 → D+ | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_atmega32/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun Pro Micro](summary.svg)](summary.svg)
<!-- atlas-category:end -->
