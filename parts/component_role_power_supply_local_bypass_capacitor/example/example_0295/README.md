<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit RS232 Pal

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0295 · 51200b

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rs232_pal_pcb_adafruit_rs232_pal_current/README.md) · [Board pattern](../../../board_pattern_interface_rs232/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rs232_pal_pcb_adafruit_rs232_pal_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C17 | 10uF | 1 → VCC, 2 → GND | Inferred association with IC2 at VCC on VCC | [B1](../../../functional_block_communication_rs232_transceiver/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
