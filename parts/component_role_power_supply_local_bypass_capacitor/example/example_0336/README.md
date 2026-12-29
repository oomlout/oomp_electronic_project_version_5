<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit USB Isolator

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0336 · 5b8893

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_isolator_pcb_adafruit_usb_isolator_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_isolator/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_isolator_pcb_adafruit_usb_isolator_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → GND, 2 → VCC | Inferred association with U2 at VDD on VCC | [B20](../../../functional_block_power_supply_isolated_converter/example/example_0001/README.md) |
| C8 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U2 at VDD on VCC | [B20](../../../functional_block_power_supply_isolated_converter/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → VDD1, 2 → GND | Inferred association with U1 at VDD1 on VDD1 | [B6](../../../functional_block_communication_usb_isolator_adum4160/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → AGND, 2 → VDD2 | Inferred association with U1 at VDD2 on VDD2 | [B6](../../../functional_block_communication_usb_isolator_adum4160/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
