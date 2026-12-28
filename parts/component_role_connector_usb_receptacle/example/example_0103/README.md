<!-- atlas-category:start -->
# USB receptacle · UBW32 MX460

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0103 · 5877c0

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_pic32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | USB-A-S | D+ → D+, D- → D-, GND → GND, VBUS → VBUS | USB connector candidate with data pair | [B32](../../../functional_block_connector_usb/example/example_0256/README.md) |
| J8 | USB-MINIB | D+ → D+, D- → D-, G1 → GND, G2 → GND, G3 → GND, G4 → GND, ID → USBID, GND → GND, VBUS → VBUS | USB connector candidate with data pair | [B33](../../../functional_block_connector_usb/example/example_0257/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
