<!-- block-examples:start -->
# Adjustable VBUS buck · LV14540DDAR · Example 8

[functional_block_power_supply_switching_converter_buck](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · antmicro / antm_2579e6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [PoE to USB-C PD adapter · 2579e6](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B4) | layout_001 | U2, C3, C4, C5, C6, C7, C8, C9, C10, C56, C57, D4, L1, R9, R13, R14, R15, R16, R18, R78, R92, D17, U12, C40 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2579e6 B4">](circuit.svg)

Diagram from 2579e6 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2579e6 | U2 · VIN | Input bypass · C3 C_4u7_1210_100V · +28V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B4) |
| 2579e6 | U2 · VIN | Input bypass · C4 C_4u7_1210_100V · +28V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B4) |
| 2579e6 | U2 · VIN | Input bypass · C5 C_4u7_1210_100V · +28V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B4) |
| 2579e6 | U2 · VIN | Input bypass · C6 C_100n_0402 · +28V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B4) |

## Components

LV14540DDAR, C_4u7_1210_100V, C_4u7_1210_100V, C_4u7_1210_100V, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_3_3_nano_farad](https://oom.lt/electronic_capacitor_0402_3_3_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), C_47u_25V_1206, C_47u_25V_1206, [electronic_capacitor_0402_47_pico_farad](https://oom.lt/electronic_capacitor_0402_47_pico_farad), C_22u_100V_2220, PDS760, L_6u8_6.1A_MPS-MPL-AL5050, [electronic_resistor_0402_27000_ohm](https://oom.lt/electronic_resistor_0402_27000_ohm), [electronic_resistor_0402_200000_ohm](https://oom.lt/electronic_resistor_0402_200000_ohm), R_7k68_0402, R_2k7_0402, R_7k5_0402, R_17k4_0402, R_0R_22.4A_0603, [electronic_resistor_0402_3300_ohm](https://oom.lt/electronic_resistor_0402_3300_ohm), [electronic_led_0603](https://oom.lt/electronic_led_0603), 74LVC06ABQ, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [2579e6 analysis](../../../../parts/oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_buck_antmicro_antm_2579e6`
<!-- block-examples:end -->
