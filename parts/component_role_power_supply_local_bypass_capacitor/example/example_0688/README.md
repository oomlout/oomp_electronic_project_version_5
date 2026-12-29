<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit USB Host BFF

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0688 · bb6eef

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_host_bff_pcb_adafruit_usb_host_bff_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_host/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_host_bff_pcb_adafruit_usb_host_bff_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B10](../../../functional_block_communication_usb_host_max3421e/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
