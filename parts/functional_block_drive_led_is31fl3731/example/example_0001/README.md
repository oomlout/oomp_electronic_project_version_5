<!-- block-examples:start -->
# LED · IS31FL3731-SALS2 · Example 1

[functional_block_drive_led_is31fl3731](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_297563

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Charlie Wing · 297563](../../../oomp_project_github_adafruit_adafruit_7x15_charlie_plex_led_feather_wing_adafruit_charlie_wing_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=297563&block=B2) | layout_001 | U1, C5, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 297563 B2">](circuit.svg)

Diagram from 297563 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 297563 | U1 · VCC | Local bypass · C4 10uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=297563&block=B2) |
| 297563 | U1 · VCC | Local bypass · C5 0.1uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=297563&block=B2) |

## Components

IS31FL3731-SALS2, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [297563 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_7x15_charlie_plex_led_feather_wing_adafruit_charlie_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_drive_led_is31fl3731_adafruit_adaf_297563`
<!-- block-examples:end -->
