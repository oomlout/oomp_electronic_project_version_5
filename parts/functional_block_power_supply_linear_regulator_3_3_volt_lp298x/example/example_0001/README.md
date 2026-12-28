<!-- block-examples:start -->
# Linear regulator · LP298XS · Example 1

[functional_block_power_supply_linear_regulator_3_3_volt_lp298x](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_43ba0d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit ADXL326 · 43ba0d](../../../oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl326_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43ba0d&block=B3) | layout_001 | IC2, C5, C1 | proposed |
| [Adafruit ADXL335 · ff6864](../../../oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl335_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6864&block=B3) | layout_001 | IC2, C5, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 43ba0d B3">](circuit.svg)

Diagram from 43ba0d · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 43ba0d | IC2 · VIN | Input bypass · C5 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43ba0d&block=B3) |
| 43ba0d | IC2 · VOUT | Output bypass · C1 10uF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43ba0d&block=B3) |
| ff6864 | IC2 · VIN | Input bypass · C5 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6864&block=B3) |
| ff6864 | IC2 · VOUT | Output bypass · C1 10uF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6864&block=B3) |

## Components

LP298XS, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [43ba0d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl326_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_3_3_volt_lp298x_adafruit_adaf_43ba0d`
<!-- block-examples:end -->
