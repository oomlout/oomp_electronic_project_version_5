<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 26

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f142cf

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit tfttouchshield · f142cf](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tfttouchshield_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B4) | layout_001 | IC4, C5 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f142cf B4">](circuit.svg)

Diagram from f142cf · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f142cf | IC4 · VIN | Input bypass · C5 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B4) |
| f142cf | IC4 · VOUT | Output bypass · C1 10uF · VCC to GND (inferred, 2.26 mm) | [B21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B21) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [f142cf analysis](../../../../parts/oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tfttouchshield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_f142cf`
<!-- block-examples:end -->
