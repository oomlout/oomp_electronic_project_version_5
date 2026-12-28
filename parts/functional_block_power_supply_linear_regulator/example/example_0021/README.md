<!-- block-examples:start -->
# Linear regulator · AP2112/RT9080-3.3 · Example 21

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_afcd33

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather ESP32 S2 · afcd33](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s2_pcb_adafruit_feather_esp32_s2_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afcd33&block=B7) | layout_001 | U2, C1, C2, C8 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on afcd33 B7">](circuit.svg)

Diagram from afcd33 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| afcd33 | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afcd33&block=B7) |
| afcd33 | U2 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afcd33&block=B7) |
| afcd33 | U2 · OUT | Output bypass · C8 10µF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afcd33&block=B7) |

## Components

AP2112/RT9080-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [afcd33 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_esp32_s2_pcb_adafruit_feather_esp32_s2_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_afcd33`
<!-- block-examples:end -->
