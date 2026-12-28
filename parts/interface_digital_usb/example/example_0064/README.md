<!-- atlas-category:start -->
# USB data · Spark Fun Main Board Double

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0064 · 2ba73a

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_double_spark_fun_main_board_double_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_double_spark_fun_main_board_double_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 124.46 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222-C | 3 → D+, 5 → D-, 35 → HOST_D+, 37 → HOST_D- | Signal names on the same connector | [B41](../../../functional_block_connector_socket_micromod/example/example_0002/README.md) |
| J3 | USB_C_2-LAYER_PADS | A6 → D+, A7 → D-, B6 → D+, B7 → D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0214/README.md) |
| J6 | MICROMOD_FUNCTION_MAIN | 35 → HOST_D+, 37 → HOST_D- | Signal names on the same connector | [B42](../../../functional_block_connector_socket_micromod/example/example_0003/README.md) |
| U3 | ESD Diode | 4 → D-, 6 → D+ | Signal names on the same device | [B53](../../../functional_block_protection_transient_suppression/example/example_0035/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun Main Board Double](summary.svg)](summary.svg)
<!-- atlas-category:end -->
