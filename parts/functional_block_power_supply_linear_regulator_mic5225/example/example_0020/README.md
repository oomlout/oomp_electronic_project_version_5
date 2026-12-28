<!-- block-examples:start -->
# Linear regulator · MIC5225-5.0 · Example 20

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a99137

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 555 PWM Output STEMMA · a99137](../../../oomp_project_github_adafruit_adafruit_555_pwm_output_stemma_pcb_adafruit_555_pwm_output_stemma_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B4) | layout_001 | U2, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a99137 B4">](circuit.svg)

Diagram from a99137 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a99137 | U2 · IN | Input bypass · C5 1 uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B4) |
| a99137 | U2 · OUT | Output bypass · C1 10uF · +5V to GND (inferred, 2.47 mm) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B9) |

## Components

MIC5225-5.0, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [a99137 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_555_pwm_output_stemma_pcb_adafruit_555_pwm_output_stemma_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_a99137`
<!-- block-examples:end -->
