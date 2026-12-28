<!-- block-examples:start -->
# Linear regulator · NCP1117ST50T3G · Example 24

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_cd5469

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Metro M0 Express · cd5469](../../../oomp_project_github_adafruit_adafruit_metro_m0_express_pcb_adafruit_metro_m0_express_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd5469&block=B4) | [layout_001](layout_001/README.md) | U1 | proposed |
| [Adafruit Metro M4 Express · 6e5c66](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_pcb_adafruit_metro_m4_express_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e5c66&block=B4) | [layout_001](layout_001/README.md) | U1 | proposed |
| [Adafruit Grand Central M4 Express · f63960](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f63960&block=B7) | [layout_001](layout_001/README.md) | U1 | proposed |
| [Adafruit Metro M7 with micro SD · 3c3c17](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_micro_sd_pcb_adafruit_metro_m7_with_micro_sd_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c3c17&block=B6) | [layout_002](layout_002/README.md) | U1 | proposed |
| [Adafruit Metro RP2040 · 89d7b0](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d7b0&block=B6) | [layout_002](layout_002/README.md) | U1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on cd5469 B4">](circuit.svg)

Diagram from cd5469 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| cd5469 | U1 · IN | Input bypass · C12 0.1uF · VIN to GND (inferred, 2.37 mm) | [B40](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd5469&block=B40) |
| 6e5c66 | U1 · IN | Input bypass · C12 0.1uF · VIN to GND (inferred, 2.38 mm) | [B46](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e5c66&block=B46) |
| f63960 | U1 | No bypass capacitor assigned from the available evidence | B7 |
| 3c3c17 | U1 | No bypass capacitor assigned from the available evidence | B6 |
| 89d7b0 | U1 | No bypass capacitor assigned from the available evidence | B6 |

## Components

NCP1117ST50T3G

First listed board · [cd5469 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_m0_express_pcb_adafruit_metro_m0_express_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_cd5469`
<!-- block-examples:end -->
