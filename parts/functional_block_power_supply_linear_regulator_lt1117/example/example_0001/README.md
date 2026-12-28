<!-- block-examples:start -->
# Linear regulator · LT1117(3V3) · Example 1

[functional_block_power_supply_linear_regulator_lt1117](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_4f78bc

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TFP401 to 40pin TFT · 4f78bc](../../../oomp_project_github_adafruit_adafruit_tfp401_hdmi_to_40_pin_tft_pcb_adafruit_tfp401_to_40pin_tft_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f78bc&block=B9) | layout_001 | U3, C13, C14 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4f78bc B9">](circuit.svg)

Diagram from 4f78bc · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4f78bc | U3 · IN | Input bypass · C13 10uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f78bc&block=B9) |
| 4f78bc | U3 · OUT | Output bypass · C14 10uF · VDD to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f78bc&block=B9) |

## Components

LT1117(3V3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [4f78bc analysis](../../../../parts/oomp_project_github_adafruit_adafruit_tfp401_hdmi_to_40_pin_tft_pcb_adafruit_tfp401_to_40pin_tft_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lt1117_adafruit_adaf_4f78bc`
<!-- block-examples:end -->
