<!-- block-examples:start -->
# Linear regulator · AP2112-3.3K · Example 19

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_53b5b4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Ultimate GPS USB C · 53b5b4](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B5) | [layout_001](layout_001/README.md) | U2, C7, C3 | proposed |
| [Adafruit Ultimate GPS USB Micro B · 300ec9](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_micro_b_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B5) | [layout_002](layout_002/README.md) | U2, C7, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 53b5b4 B5">](circuit.svg)

Diagram from 53b5b4 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 53b5b4 | U2 · IN | Input bypass · C3 10uF · VBUS to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B5) |
| 53b5b4 | U2 · IN | Input bypass · C7 0.1uF · VBUS to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B5) |
| 300ec9 | U2 · IN | Input bypass · C3 10uF · VBUS to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B5) |
| 300ec9 | U2 · IN | Input bypass · C7 0.1uF · VBUS to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B5) |

## Components

AP2112-3.3K, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [53b5b4 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_53b5b4`
<!-- block-examples:end -->
