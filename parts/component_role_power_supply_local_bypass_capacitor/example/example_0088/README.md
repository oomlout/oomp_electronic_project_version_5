<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Macro Pad 2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0088 · 16958c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/README.md) · [Board pattern](../../../board_pattern_input_keypad/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 1uF | 1 → 1.2V, 2 → GND | Recorded association with IC3 at DVDD on 1.2V | [B9](../../../functional_block_controller_microcontroller_rp2040/example/example_0004/README.md) |
| C3 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC3 at DVDD on 1.2V | [B9](../../../functional_block_controller_microcontroller_rp2040/example/example_0004/README.md) |
| C4 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC3 at DVDD on 1.2V | [B9](../../../functional_block_controller_microcontroller_rp2040/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
