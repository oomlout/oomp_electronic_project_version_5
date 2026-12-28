<!-- block-examples:start -->
# Linear regulator · AP2112 · Example 40

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c5c867

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 1.9in 320x170 Color IPS TFT · c5c867](../../../oomp_project_github_adafruit_adafruit_1_9in_320x170_color_ips_tft_pcb_adafruit_1_9in_320x170_color_ips_tft_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5c867&block=B4) | layout_001 | IC2, C3, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c5c867 B4">](circuit.svg)

Diagram from c5c867 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c5c867 | IC2 · VIN | Input bypass · C1 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5c867&block=B4) |
| c5c867 | IC2 · VOUT | Output bypass · C3 0.1uF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5c867&block=B4) |

## Components

AP2112, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [c5c867 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_1_9in_320x170_color_ips_tft_pcb_adafruit_1_9in_320x170_color_ips_tft_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_c5c867`
<!-- block-examples:end -->
