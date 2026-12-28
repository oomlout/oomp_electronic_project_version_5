<!-- atlas-category:start -->
# USB data · SparkFun Thing Plus - ESP32-C5

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0153 · 69d444

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | DT1042-04SO | 1 → USB_D+, 3 → USB_D-, 4 → USB_D-, 6 → USB_D+ | Signal names on the same device | [B13](../../../functional_block_analog_diode/example/example_0428/README.md) |
| J2 | USB_C_Receptacle | A6 → USB_D+, A7 → USB_D-, B6 → USB_D+, B7 → USB_D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0269/README.md) |
| U1 | ESP32-C5-WROOM-1 | 13 → USB_D-, 14 → USB_D+ | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0046/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on SparkFun Thing Plus - ESP32-C5](summary.svg)](summary.svg)
<!-- atlas-category:end -->
