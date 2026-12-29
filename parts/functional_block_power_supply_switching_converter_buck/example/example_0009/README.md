<!-- block-examples:start -->
# 5 V buck · LV14540DDAR · Example 9

[functional_block_power_supply_switching_converter_buck](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · antmicro / antm_2579e6_b5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [PoE to USB-C PD adapter · 2579e6](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B5) | layout_001 | U7, C17, C18, C19, C20, C21, C22, C23, C24, C55, D5, L3, R24, R25, R26, R80, D16, R91 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2579e6 B5">](circuit.svg)

Diagram from 2579e6 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2579e6 | U7 · VIN | Input bypass · C17 C_4u7_1210_100V · +28V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B5) |
| 2579e6 | U7 · VIN | Input bypass · C18 C_4u7_1210_100V · +28V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B5) |
| 2579e6 | U7 · VIN | Input bypass · C19 C_4u7_1210_100V · +28V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B5) |
| 2579e6 | U7 · VIN | Input bypass · C20 C_100n_0402 · +28V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B5) |

## Components

LV14540DDAR, C_4u7_1210_100V, C_4u7_1210_100V, C_4u7_1210_100V, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_3_3_nano_farad](https://oom.lt/electronic_capacitor_0402_3_3_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), C_47u_25V_1206, C_47u_25V_1206, [electronic_capacitor_0402_47_pico_farad](https://oom.lt/electronic_capacitor_0402_47_pico_farad), 1N5819HW-7-F, L_4u7_1.55A_Bourns-SRP2512A, [electronic_resistor_0402_27000_ohm](https://oom.lt/electronic_resistor_0402_27000_ohm), [electronic_resistor_0402_200000_ohm](https://oom.lt/electronic_resistor_0402_200000_ohm), [electronic_resistor_0402_33000_ohm](https://oom.lt/electronic_resistor_0402_33000_ohm), R_0R_22.4A_0603, [electronic_led_0603](https://oom.lt/electronic_led_0603), [electronic_resistor_0402_3300_ohm](https://oom.lt/electronic_resistor_0402_3300_ohm)

First listed board · [2579e6 analysis](../../../../parts/oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_buck_antmicro_antm_2579e6_b5`
<!-- block-examples:end -->
