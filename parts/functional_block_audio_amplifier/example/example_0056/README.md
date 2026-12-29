<!-- block-examples:start -->
# Speaker output · NS4150B · Example 56

[functional_block_audio_amplifier](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · seeed_studio / seee_0151a1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [reCamera S101 OV5647 v1.1 · 0151a1](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B8) | layout_001 | U3, C18, C19, C20, C21, C22, C23, C24, C25, R12, R13, R14, R15, R16, R17, J3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0151a1 B8">](circuit.svg)

Diagram from 0151a1 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0151a1 | U3 · VCC | Local bypass · C20 10uF · Net-(U3-VCC) to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B8) |
| 0151a1 | U3 · VCC | Local bypass · C21 100nF · Net-(U3-VCC) to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B8) |
| 0151a1 | U3 · VCC | Local bypass · C22 1uF · Net-(U3-VCC) to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1&block=B8) |

## Components

NS4150B, [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), 100nF, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), 100nF, 1nF, 1nF, 30K, 30K, [electronic_resistor_0201_0_ohm](https://oom.lt/electronic_resistor_0201_0_ohm), [electronic_resistor_0201_10000_ohm](https://oom.lt/electronic_resistor_0201_10000_ohm), [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), 1.25-2A-WT

First listed board · [0151a1 analysis](../../../../parts/oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_amplifier_seeed_studio_seee_0151a1`
<!-- block-examples:end -->
