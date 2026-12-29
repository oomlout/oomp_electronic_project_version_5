<!-- block-examples:start -->
# Fan controller · MAX31740ATA+T · Example 1

[functional_block_drive_fan](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · antmicro / antm_2579e6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [PoE to USB-C PD adapter · 2579e6](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B13) | layout_001 | U14, RT1, R95, R96, R98, R103, R104, R105, R106, R107, R108, C45, C48, C60, C61, J4, R97, Q5, Q6, C49, C59, R99, R100, R101, R102, R109, R110 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2579e6 B13">](circuit.svg)

Diagram from 2579e6 · B13. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2579e6 | U14 · VDD | Local bypass · C45 C_100n_0402 · VCC to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B13) |

## Components

MAX31740ATA+T, RT_NTC_10k_0603, [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), [electronic_resistor_0402_5600_ohm](https://oom.lt/electronic_resistor_0402_5600_ohm), [electronic_resistor_0402_12000_ohm](https://oom.lt/electronic_resistor_0402_12000_ohm), [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), C_390p_50V_0402, C_1u_25V_0402, C_1u_25V_0402, Molex_KK_1x4_0470531000, [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), BC817-25W, SSM3J332R, [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), C_10u_10V_0402, [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm), R_9k1_0402, [electronic_resistor_0402_33000_ohm](https://oom.lt/electronic_resistor_0402_33000_ohm), [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm), R_0R_22.4A_0603, R_0R_22.4A_0603

First listed board · [2579e6 analysis](../../../../parts/oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_drive_fan_antmicro_antm_2579e6`
<!-- block-examples:end -->
