<!-- block-examples:start -->
# Linear regulator · V_REG_LDOSMD · Example 98

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_9e331d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Graphic LCD Backpack · 9e331d](../../../oomp_project_github_sparkfun_graphic_lcd_serial_backpack_graphic_lcd_backpack_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B4) | layout_001 | U1, C1, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 9e331d B4">](circuit.svg)

Diagram from 9e331d · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 9e331d | U1 · OUT | Output bypass · C1 0.1uF · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B4) |
| 9e331d | U1 · OUT | Output bypass · C4 10uF · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e331d&block=B4) |

## Components

V_REG_LDOSMD, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [9e331d analysis](../../../../parts/oomp_project_github_sparkfun_graphic_lcd_serial_backpack_graphic_lcd_backpack_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_9e331d`
<!-- block-examples:end -->
