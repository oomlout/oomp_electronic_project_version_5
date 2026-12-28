<!-- block-examples:start -->
# Environmental sensor · BME280 · Example 13

[functional_block_sensor_environmental_bme280](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_58bfda

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Micro Mod Weather Carrier · 58bfda](../../../oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58bfda&block=B8) | layout_001 | U1, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 58bfda B8">](circuit.svg)

Diagram from 58bfda · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 58bfda | U1 · VDD | Local bypass · C3 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58bfda&block=B8) |
| 58bfda | U1 · VDDIO | Local bypass · C4 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=58bfda&block=B8) |

## Components

BME280, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [58bfda analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_bme280_sparkfun_spar_58bfda`
<!-- block-examples:end -->
