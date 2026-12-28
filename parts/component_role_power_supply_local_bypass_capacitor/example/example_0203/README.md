<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit ADS7128 8 Channel ADC and GPIO Expander

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0203 · 362da6

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ads7128_8_channel_adc_and_gpio_expander_pcb_adafruit_ads7128_8_channel_adc_and_gpio_expander_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ads7128_8_channel_adc_and_gpio_expander_pcb_adafruit_ads7128_8_channel_adc_and_gpio_expander_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → AVDD, 2 → GND | Inferred association with U1 at AVDD on AVDD | [B3](../../../functional_block_analog_converter_ads7128/example/example_0001/README.md) |
| C6 | 1uF | 1 → DVDD, 2 → GND | Inferred association with U1 at DVDD on DVDD | [B3](../../../functional_block_analog_converter_ads7128/example/example_0001/README.md) |
| C7 | 1uF | 1 → AVDD, 2 → GND | Inferred association with U1 at AVDD on AVDD | [B3](../../../functional_block_analog_converter_ads7128/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
