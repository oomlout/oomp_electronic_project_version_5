<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit FT232 H Original

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0232 · 3fe99a

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_original_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_original_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → VCCA, 2 → GND | Inferred association with IC2 at VCCA on VCCA | [B10](../../../functional_block_communication_usb_bridge_ft232h/example/example_0001/README.md) |
| C6 | 0.1uF | 1 → +3V3, 2 → GND | Inferred association with IC2 at VCCIO on +3V3 | [B10](../../../functional_block_communication_usb_bridge_ft232h/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
