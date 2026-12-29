<!-- atlas-category:start -->
# Regulating element · Adafruit TS3 USB30 USB 1 to 2 Switch

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0390 · 7c4382

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ts3_usb30_pcb_adafruit_ts3_usb30_usb_1_to_2_switch_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_switch/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ts3_usb30_pcb_adafruit_ts3_usb30_usb_1_to_2_switch_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP2127K-3.3 | 1 → VBUS, 2 → GND, 3 → VBUS, 5 → 3.3V | Primary device in power supply/linear regulator/ap2127 | [B2](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0015/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
