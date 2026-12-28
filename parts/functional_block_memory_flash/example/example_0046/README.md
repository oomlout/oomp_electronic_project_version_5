<!-- block-examples:start -->
# Flash · W25QXX128MBIT-6X5 · Example 46

[functional_block_memory_flash](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_3339c7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Micro Mod Teensy · 3339c7](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_current/README.md#inside-the-board) | [B23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3339c7&block=B23) | [layout_001](layout_001/README.md) | U4 | proposed |
| [Micro Mod Teensy Lockable · 521f34](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/README.md#inside-the-board) | [B23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=521f34&block=B23) | [layout_002](layout_002/README.md) | U4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3339c7 B23">](circuit.svg)

Diagram from 3339c7 · B23. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3339c7 | U4 · VDD | Local bypass · C29 0.22uF · 3.3V_CONTROLLED to GND (inferred, 1.07 mm) | [B25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3339c7&block=B25) |
| 521f34 | U4 · VDD | Local bypass · C29 0.22uF · 3.3V_CONTROLLED to GND (inferred, 1.07 mm) | [B25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=521f34&block=B25) |

## Components

W25QXX128MBIT-6X5

First listed board · [3339c7 analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_memory_flash_sparkfun_spar_3339c7`
<!-- block-examples:end -->
