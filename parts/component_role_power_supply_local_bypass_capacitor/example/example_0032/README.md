<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit ADS7830 Breakout PCB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0032 · 0ad2ba

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ads7830_pcb_adafruit_ads7830_breakout_pcb_current/README.md) · [Board pattern](../../../board_pattern_analog_adc/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ads7830_pcb_adafruit_ads7830_breakout_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 1uF | 1 → AVDD, 2 → GND | Recorded association with IC1 at VDD on AVDD | [B1](../../../functional_block_analog_converter_ads7830/example/example_0001/README.md) |
| C4 | 10uF | 1 → AVDD, 2 → GND | Recorded association with IC1 at VDD on AVDD | [B1](../../../functional_block_analog_converter_ads7830/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
