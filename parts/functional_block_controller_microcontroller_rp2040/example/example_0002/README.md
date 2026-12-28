<!-- block-examples:start -->
# Microcontroller · RP2040_QFN56 · Example 2

[functional_block_controller_microcontroller_rp2040](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_040a10

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather RP2040 Scorpio · 040a10](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_scorpio_pcb_adafruit_feather_rp2040_scorpio_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=040a10&block=B6) | layout_001 | IC1, C14, C18, C6, C7, C9, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 040a10 B6">](circuit.svg)

Diagram from 040a10 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 040a10 | IC1 · DVDD | Local bypass · C18 0.1uF · 1.2V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=040a10&block=B6) |
| 040a10 | IC1 · DVDD | Local bypass · C6 0.1uF · 1.2V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=040a10&block=B6) |
| 040a10 | IC1 · DVDD | Local bypass · C7 0.1uF · 1.2V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=040a10&block=B6) |
| 040a10 | IC1 · DVDD | Local bypass · C8 1uF · 1.2V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=040a10&block=B6) |

## Components

[electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [040a10 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_rp2040_scorpio_pcb_adafruit_feather_rp2040_scorpio_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_rp2040_adafruit_adaf_040a10`
<!-- block-examples:end -->
