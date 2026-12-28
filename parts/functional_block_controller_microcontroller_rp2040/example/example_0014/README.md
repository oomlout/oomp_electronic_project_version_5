<!-- block-examples:start -->
# Microcontroller · RP2040 · Example 14

[functional_block_controller_microcontroller_rp2040](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_caf987

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [picodvi · caf987](../../../oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B6) | layout_001 | U1, C13, C4, C5, C8, C9, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on caf987 B6">](circuit.svg)

Diagram from caf987 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| caf987 | U1 · DVDD | Local bypass · C3 1u · +1V1 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B6) |
| caf987 | U1 · DVDD | Local bypass · C5 100n · +1V1 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B6) |
| caf987 | U1 · DVDD | Local bypass · C8 100n · +1V1 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B6) |

## Components

[electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [caf987 analysis](../../../../parts/oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_rp2040_adafruit_adaf_caf987`
<!-- block-examples:end -->
