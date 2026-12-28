<!-- atlas-category:start -->
# USB data · u-blox NEO-F10N

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0068 · 3053ef

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/README.md) · [Board pattern](../../../board_pattern_communication_gnss/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle | A6 → /D+, A7 → /D-, B6 → /D+, B7 → /D- | Signal names on the same connector | [B22](../../../functional_block_connector_usb/example/example_0215/README.md) |
| U1 | DT1042-04SO | 4 → /D-, 6 → /D+ | Signal names on the same device | [B27](../../../functional_block_protection_transient_suppression/example/example_0036/README.md) |
| U8 | CH340C | 5 → /D+, 6 → /D- | Signal names on the same device | [B12](../../../functional_block_communication_usb_uart_ch340/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on u-blox NEO-F10N](summary.svg)](summary.svg)
<!-- atlas-category:end -->
