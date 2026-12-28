<!-- atlas-category:start -->
# USB data · Dual Port Logging Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0357 · fb2b56

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_data_logger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D3 | PRTR5V0U2F | 1 → D+, 3 → D-, 4 → D-_IN, 6 → D+_IN | Signal names on the same device | [B72](../../../functional_block_protection_transient_suppression/example/example_0116/README.md) |
| IC1 | USB224X_2241_V04 | 2 → D+, 3 → D- | Signal names on the same device | [B56](../../../functional_block_interface_usb_storage/example/example_0001/README.md) |
| J1 | USB_C_4-LAYER_PADS | A6 → D+_IN, A7 → D-_IN, B6 → D+_IN, B7 → D-_IN | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0387/README.md) |
| JP4 | USB_SOLDER_PADS | D+ → D+_IN, D- → D-_IN | Signal names on the same connector | [B51](../../../functional_block_connector_contact/example/example_0436/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Dual Port Logging Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
