<!-- block-examples:start -->
# Camera 2.8 V · SGM2036S-2.8XXDH4G/TR · Example 1

[functional_block_power_supply_linear_regulator_2_8_volt_sgm2036](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · seeed_studio / seee_0151a1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [reCamera S101 OV5647 v1.1 · 0151a1](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B3) | layout_001 | U1, C5, C6, C11, R5, C27 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0151a1 B3">](circuit.svg)

Diagram from 0151a1 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0151a1 | U1 · IN | Input bypass · C5 4.7uF · 3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B3) |
| 0151a1 | U1 · OUT | Output bypass · C11 100nF · CAM_2V8 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B3) |
| 0151a1 | U1 · OUT | Output bypass · C6 10uF · CAM_2V8 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B3) |

## Components

SGM2036S-2.8XXDH4G/TR, [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad), 100nF, [electronic_resistor_0201_1000_ohm](https://oom.lt/electronic_resistor_0201_1000_ohm), 100nF

First listed board · [0151a1 analysis](../../../../parts/oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_2_8_volt_sgm2036_seeed_studio_seee_0151a1`
<!-- block-examples:end -->
