<!-- block-examples:start -->
# Microcontroller · PIC24FJ256GB206 · Example 1

[functional_block_controller_microcontroller_pic24](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_149812

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [IOIO OTG · 149812](../../../oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=149812&block=B3) | layout_001 | U1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 149812 B3">](circuit.svg)

Diagram from 149812 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 149812 | U1 · VDD | Local bypass · C2 0.1uF · 3.3V to GND (inferred, 2.74 mm) | [B33](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=149812&block=B33) |
| 149812 | U1 · VDD | Local bypass · C3 0.1uF · 3.3V to GND (inferred, 2.10 mm) | [B34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=149812&block=B34) |
| 149812 | U1 · VUSB | Local bypass · C5 0.1uF · 3.3V to GND (inferred, 2.32 mm) | [B36](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=149812&block=B36) |

## Components

PIC24FJ256GB206

First listed board · [149812 analysis](../../../../parts/oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_pic24_sparkfun_spar_149812`
<!-- block-examples:end -->
