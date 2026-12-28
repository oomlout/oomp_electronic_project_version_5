<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 19

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a39afc_b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Si1145 Breakout · a39afc](../../../oomp_project_github_adafruit_adafruit_si1145_light_sensor_pcb_adafruit_si1145_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a39afc&block=B3) | [layout_001](layout_001/README.md) | U2, C2 | proposed |
| [Adafruit HTU21 DF Breakout · e4254e](../../../oomp_project_github_adafruit_adafruit_htu21_d_breakout_pcb_adafruit_htu21_df_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4254e&block=B3) | [layout_002](layout_002/README.md) | U2, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a39afc B3">](circuit.svg)

Diagram from a39afc · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a39afc | U2 · IN | Input bypass · C2 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a39afc&block=B3) |
| a39afc | U2 · OUT | Output bypass · C1 10uF · +3V3 to GND (inferred, 1.98 mm) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a39afc&block=B7) |
| e4254e | U2 · IN | Input bypass · C2 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4254e&block=B3) |
| e4254e | U2 · OUT | Output bypass · C3 10uF · +3V3 to GND (inferred, 2.87 mm) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4254e&block=B6) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [a39afc analysis](../../../../parts/oomp_project_github_adafruit_adafruit_si1145_light_sensor_pcb_adafruit_si1145_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_a39afc_b3`
<!-- block-examples:end -->
