<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit USB Host Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0899 · fa5936

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_host/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VCC on 3.3V | [B1](../../../functional_block_communication_usb_host_max3421e/example/example_0002/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VCC on 3.3V | [B1](../../../functional_block_communication_usb_host_max3421e/example/example_0002/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VCC on 3.3V | [B1](../../../functional_block_communication_usb_host_max3421e/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
