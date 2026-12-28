<!-- block-examples:start -->
# Linear regulator · AP2112/RT9080-3.3 · Example 13

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_9b9739

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit ESP32 S3 8 MB No PSRAM · 9b9739](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b9739&block=B7) | layout_001 | U2, C1, C2, C8 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 9b9739 B7">](circuit.svg)

Diagram from 9b9739 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 9b9739 | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b9739&block=B7) |
| 9b9739 | U2 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b9739&block=B7) |
| 9b9739 | U2 · OUT | Output bypass · C8 10µF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b9739&block=B7) |

## Components

AP2112/RT9080-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [9b9739 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_9b9739`
<!-- block-examples:end -->
