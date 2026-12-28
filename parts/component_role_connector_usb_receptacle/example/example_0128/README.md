<!-- atlas-category:start -->
# USB receptacle · sparkfun samd21 mini breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0128 · 70557d

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd21/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | USB-ABCONN-11794 | D+1 → USB_D+, D-1 → USB_D-, ID1 → Net-(JP3-USBID), GND1 → GND, VBUS1 → Net-(JP3-VBUS), SHIELD1 → GND, SHIELD2 → GND, SHIELD3 → GND | USB connector candidate with data pair | [B19](../../../functional_block_connector_usb/example/example_0273/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
