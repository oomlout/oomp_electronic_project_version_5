<!-- block-examples:start -->
# Linear regulator · RT9193 · Example 7

[functional_block_power_supply_linear_regulator_rt9193](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e519ca

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit OLED 128x32 Mono I2 C · e519ca](../../../oomp_project_github_adafruit_adafruit_128x32_i2_c_oled_breakout_pcb_adafruit_oled_128x32_mono_i2_c_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca&block=B5) | layout_001 | U1, C7, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e519ca B5">](circuit.svg)

Diagram from e519ca · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e519ca | U1 · IN | Input bypass · C7 10uF · VIN to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca&block=B5) |
| e519ca | U1 · OUT | Output bypass · C4 1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e519ca&block=B5) |

## Components

RT9193, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [e519ca analysis](../../../../parts/oomp_project_github_adafruit_adafruit_128x32_i2_c_oled_breakout_pcb_adafruit_oled_128x32_mono_i2_c_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9193_adafruit_adaf_e519ca`
<!-- block-examples:end -->
