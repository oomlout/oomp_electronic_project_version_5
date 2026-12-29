<!-- block-examples:start -->
# Camera 1.5 V · SGM2036S-1.5XXDH4G/TR · Example 1

[functional_block_power_supply_linear_regulator_1_5_volt_sgm2036](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · seeed_studio / seee_0151a1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [reCamera S101 OV5647 v1.1 · 0151a1](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B4) | layout_001 | U2, C12, C13, C14, R10, C28 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0151a1 B4">](circuit.svg)

Diagram from 0151a1 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0151a1 | U2 · IN | Input bypass · C12 4.7uF · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B4) |
| 0151a1 | U2 · OUT | Output bypass · C13 100nF · CAM_1V5 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B4) |
| 0151a1 | U2 · OUT | Output bypass · C14 10uF · CAM_1V5 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B4) |

## Components

SGM2036S-1.5XXDH4G/TR, [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad), 100nF, [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad), [electronic_resistor_0201_100000_ohm](https://oom.lt/electronic_resistor_0201_100000_ohm), 100nF

First listed board · [0151a1 analysis](../../../../parts/oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_1_5_volt_sgm2036_seeed_studio_seee_0151a1`
<!-- block-examples:end -->
