<!-- atlas-category:start -->
# USB data · PoE to USB-C PD adapter

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0366 · 2579e6

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 112 × 56 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | USB-C_GCT_USB4105-GF-A | A6 → /FTDI USB-I2C converter/D+, A7 → /FTDI USB-I2C converter/D-, B6 → /FTDI USB-I2C converter/D+, B7 → /FTDI USB-I2C converter/D- | Signal names on the same connector | [B11](../../../functional_block_connector_usb_type_c/example/example_0007/README.md) |
| U10 | TPD4E05U06QDQARQ1 | 1 → /FTDI USB-I2C converter/D-, 2 → /FTDI USB-I2C converter/D+, 9 → /FTDI USB-I2C converter/D+, 10 → /FTDI USB-I2C converter/D- | Signal names on the same device | [B11](../../../functional_block_connector_usb_type_c/example/example_0007/README.md) |
| U5 | FT4232H_VQFN | 7 → /FTDI USB-I2C converter/D-, 8 → /FTDI USB-I2C converter/D+ | Signal names on the same device | [B9](../../../functional_block_communication_usb_bridge/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on PoE to USB-C PD adapter](summary.svg)](summary.svg)
<!-- atlas-category:end -->
