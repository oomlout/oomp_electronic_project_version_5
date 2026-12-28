<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit ADS1115 ADC STEMMA QT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0347 · 5e1955

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1115_adc_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_analog_adc/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1115_adc_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10µF | 1 → AGND, 2 → AVDD | Recorded association with U1 at VDD on AVDD | [B1](../../../functional_block_analog_converter_ads1015/example/example_0003/README.md) |
| C5 | 0.1uF | 1 → AVDD, 2 → AGND | Recorded association with U1 at VDD on AVDD | [B1](../../../functional_block_analog_converter_ads1015/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
