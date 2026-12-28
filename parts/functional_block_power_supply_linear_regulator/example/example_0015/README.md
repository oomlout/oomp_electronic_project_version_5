<!-- block-examples:start -->
# Linear regulator · RT9080/AP2112-3.3 · Example 15

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a2d62c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather ESP32 S2rse TFT · a2d62c](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2d62c&block=B9) | layout_001 | U2, C1, C2, C8 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a2d62c B9">](circuit.svg)

Diagram from a2d62c · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a2d62c | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2d62c&block=B9) |
| a2d62c | U2 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2d62c&block=B9) |
| a2d62c | U2 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2d62c&block=B9) |

## Components

RT9080/AP2112-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [a2d62c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_a2d62c`
<!-- block-examples:end -->
