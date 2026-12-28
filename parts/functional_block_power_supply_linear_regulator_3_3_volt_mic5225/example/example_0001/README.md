<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 1

[functional_block_power_supply_linear_regulator_3_3_volt_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_abac98

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit BMP280 · abac98](../../../oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abac98&block=B4) | [layout_001](layout_001/README.md) | U2, C1, C3 | proposed |
| [Adafruit BME280 · 9a9482](../../../oomp_project_github_adafruit_adafruit_bme280_breakout_pcb_adafruit_bme280_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9a9482&block=B4) | [layout_001](layout_001/README.md) | U2, C1, C3 | proposed |
| [Adafruit 160x80 TFT · 4cad27](../../../oomp_project_github_adafruit_adafruit_0_96_160x80_tft_display_breakout_pcb_adafruit_0_96in_160x80_tft_display_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27&block=B4) | [layout_002](layout_002/README.md) | U2, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on abac98 B4">](circuit.svg)

Diagram from abac98 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| abac98 | U2 · IN | Input bypass · C1 10uF · 5.0V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abac98&block=B4) |
| abac98 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abac98&block=B4) |
| 9a9482 | U2 · IN | Input bypass · C1 10uF · 5.0V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9a9482&block=B4) |
| 9a9482 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9a9482&block=B4) |
| 4cad27 | U2 · IN | Input bypass · C2 10µF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27&block=B4) |
| 4cad27 | U2 · OUT | Output bypass · C1 10µF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27&block=B4) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [abac98 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_3_3_volt_mic5225_adafruit_adaf_abac98`
<!-- block-examples:end -->
