<!-- atlas-category:start -->
# USB receptacle · IOIO OTG

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0028 · 149812

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_pic24/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP21 | AB MICRO USB | D+1 → D+, D-1 → D-, ID1 → USBID, GND1 → GND, VBUS1 → VBUS, SHIELD1 → ANCHOR1, SHIELD2 → ANCHOR1, SHIELD3 → ANCHOR1 | USB connector candidate with data pair | [B31](../../../functional_block_connector_usb/example/example_0198/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
