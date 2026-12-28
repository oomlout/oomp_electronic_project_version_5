<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Neo Trellis M4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0412 · 726526

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/README.md) · [Board pattern](../../../board_pattern_controller_keypad/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C20 | 10uF | 1 → AVDD, 2 → VSS | Recorded association with IC4 at VDDA on AVDD | [B37](../../../functional_block_controller_microcontroller_atsamd51gtqfn48/example/example_0002/README.md) |
| C21 | 1uF | 1 → AVDD, 2 → VSS | Recorded association with IC4 at VDDA on AVDD | [B37](../../../functional_block_controller_microcontroller_atsamd51gtqfn48/example/example_0002/README.md) |
| C12 | 1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VCC on 3.3V | [B101](../../../functional_block_memory_flash/example/example_0020/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
