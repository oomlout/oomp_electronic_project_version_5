<!-- block-examples:start -->
# Flash · W25Q128JVS · Example 2

[functional_block_memory_flash](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_12377b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Minimal P4 · 12377b](../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/README.md#inside-the-board) | [B27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B27) | layout_001 | U3, C30, C31 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 12377b B27">](circuit.svg)

Diagram from 12377b · B27. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 12377b | U3 · VCC | Local bypass · C30 1uF · /VDD_FLASH to GND | [B27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B27) |
| 12377b | U3 · VCC | Local bypass · C31 0.1uF · /VDD_FLASH to GND | [B27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B27) |

## Components

W25Q128JVS, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [12377b analysis](../../../../parts/oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_memory_flash_adafruit_adaf_12377b`
<!-- block-examples:end -->
