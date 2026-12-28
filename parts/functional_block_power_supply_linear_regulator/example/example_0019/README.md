<!-- block-examples:start -->
# Linear regulator · NCP1117ST50T3G · Example 19

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_aa550e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Metro ESP32 S2 · aa550e](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa550e&block=B8) | layout_001 | U1, C12, C3 | proposed |
| [Adafruit Metro ESP32 S3 · cd4e92](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd4e92&block=B8) | layout_001 | U1, C12, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on aa550e B8">](circuit.svg)

Diagram from aa550e · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| aa550e | U1 · IN | Input bypass · C12 0.1uF · VIN to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa550e&block=B8) |
| aa550e | U1 · OUT | Output bypass · C3 10uF · +5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa550e&block=B8) |
| cd4e92 | U1 · IN | Input bypass · C12 0.1uF · VIN to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd4e92&block=B8) |
| cd4e92 | U1 · OUT | Output bypass · C3 10uF · +5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd4e92&block=B8) |

## Components

NCP1117ST50T3G, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [aa550e analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_aa550e`
<!-- block-examples:end -->
