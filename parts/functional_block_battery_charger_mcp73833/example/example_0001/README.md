<!-- block-examples:start -->
# Charger · MCP73833T-AMI/MF · Example 1

[functional_block_battery_charger_mcp73833](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_0bcb93

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit USB Li Ion Li Poly Charger · 0bcb93](../../../oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0bcb93&block=B1) | layout_001 | U1, C2, C1 | proposed |
| [MCP73833 QFN · bb025e](../../../oomp_project_github_adafruit_adafruit_mcp73833_pcb_mcp73833_qfn_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb025e&block=B1) | layout_001 | U1, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0bcb93 B1">](circuit.svg)

Diagram from 0bcb93 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0bcb93 | U1 · VDD1 | Local bypass · C2 10uF · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0bcb93&block=B1) |
| bb025e | U1 · VDD1 | Local bypass · C2 10uF · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb025e&block=B1) |

## Components

MCP73833T-AMI/MF, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [0bcb93 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73833_adafruit_adaf_0bcb93`
<!-- block-examples:end -->
