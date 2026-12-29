<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit FT232 H

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0667 · b60507

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C7 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with IC2 at VCCIO on VCC | [B15](../../../functional_block_communication_usb_bridge_ft232h/example/example_0002/README.md) |
| C5 | 10uF | 1 → VCC, 2 → GND | Inferred association with IC1 at VCC on VCC | [B1](../../../functional_block_memory_serial_eeprom/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
