<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit AD5693 R Breakout Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0414 · 728496

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ad5693_r_breakout_board_pcb_adafruit_ad5693_r_breakout_board_current/README.md) · [Board pattern](../../../board_pattern_analog_dac/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ad5693_r_breakout_board_pcb_adafruit_ad5693_r_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → VCC, 2 → GND | Recorded association with IC2 at VDD on VCC | [B1](../../../functional_block_analog_converter_ad5693r/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with IC2 at VDD on VCC | [B1](../../../functional_block_analog_converter_ad5693r/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
