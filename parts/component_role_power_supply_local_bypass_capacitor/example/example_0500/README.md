<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit NAU7802 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0500 · 8afcd2

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_nau7802_pcb_adafruit_nau7802_breakout_current/README.md) · [Board pattern](../../../board_pattern_analog_adc/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_nau7802_pcb_adafruit_nau7802_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.1uF | 1 → GND, 2 → AVDD | Recorded association with IC1 at AVDD on AVDD | [B1](../../../functional_block_analog_converter_nau7802/example/example_0001/README.md) |
| C5 | 1uF | 1 → GND, 2 → AVDD | Recorded association with IC1 at AVDD on AVDD | [B1](../../../functional_block_analog_converter_nau7802/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
