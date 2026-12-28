<!-- block-examples:start -->
# Linear regulator · NCP115ASN330 · Example 1

[functional_block_power_supply_linear_regulator_ncp115](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_caf987

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [picodvi · caf987](../../../oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B7) | layout_001 | U2, C1, C7 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on caf987 B7">](circuit.svg)

Diagram from caf987 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| caf987 | U2 · IN | Input bypass · C7 1u · VBUS to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B7) |
| caf987 | U2 · OUT | Output bypass · C1 1u · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B7) |

## Components

NCP115ASN330, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [caf987 analysis](../../../../parts/oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ncp115_adafruit_adaf_caf987`
<!-- block-examples:end -->
