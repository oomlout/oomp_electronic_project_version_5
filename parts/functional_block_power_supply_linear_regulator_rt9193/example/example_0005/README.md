<!-- block-examples:start -->
# Linear regulator · RT9193-33GB · Example 5

[functional_block_power_supply_linear_regulator_rt9193](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c4e37d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 1.8 TFTshield · c4e37d](../../../oomp_project_github_adafruit_adafruit_1_8_tft_shield_pcb_adafruit_1_8_tftshield_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B4) | layout_001 | IC2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c4e37d B4">](circuit.svg)

Diagram from c4e37d · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c4e37d | IC2 · VIN | Input bypass · C1 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B4) |
| c4e37d | IC2 · VOUT | Output bypass · C2 10uF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4e37d&block=B4) |

## Components

RT9193-33GB, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [c4e37d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_1_8_tft_shield_pcb_adafruit_1_8_tftshield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9193_adafruit_adaf_c4e37d`
<!-- block-examples:end -->
