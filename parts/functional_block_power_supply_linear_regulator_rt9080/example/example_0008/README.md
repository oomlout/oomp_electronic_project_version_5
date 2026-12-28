<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 8

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_ef9673

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather RP2040 Prop Maker · ef9673](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef9673&block=B8) | layout_001 | U2, C4, C15 | proposed |
| [Adafruit Feather RP2040 Think Ink · dc3a29](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_think_ink_adafruit_feather_rp2040_think_ink_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc3a29&block=B6) | layout_001 | U2, C4, C15 | proposed |
| [Adafruit RP2040 CAN Bus Feather · 02a790](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02a790&block=B6) | layout_001 | U2, C4, C15 | proposed |
| [Adafruit Feather RP2040 Adalogger · 52d1e8](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52d1e8&block=B11) | layout_001 | U2, C4, C15 | proposed |
| [Adafruit Feather RP2040 USB Host · 358d68](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B13) | layout_001 | U2, C4, C15 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ef9673 B8">](circuit.svg)

Diagram from ef9673 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ef9673 | U2 · OUT | Output bypass · C15 1uF/25V · +3V3 to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef9673&block=B8) |
| ef9673 | U2 · OUT | Output bypass · C4 10uF/16V · +3V3 to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef9673&block=B8) |
| dc3a29 | U2 · OUT | Output bypass · C15 1uF/25V · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc3a29&block=B6) |
| dc3a29 | U2 · OUT | Output bypass · C4 10uF/16V · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc3a29&block=B6) |
| 02a790 | U2 · OUT | Output bypass · C15 1uF/25V · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02a790&block=B6) |
| 02a790 | U2 · OUT | Output bypass · C4 10uF/16V · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02a790&block=B6) |
| 52d1e8 | U2 · OUT | Output bypass · C15 1uF/25V · +3V3 to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52d1e8&block=B11) |
| 52d1e8 | U2 · OUT | Output bypass · C4 10uF/16V · +3V3 to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52d1e8&block=B11) |
| 358d68 | U2 · OUT | Output bypass · C15 1uF/25V · +3V3 to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B13) |
| 358d68 | U2 · OUT | Output bypass · C4 10uF/16V · +3V3 to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B13) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [ef9673 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_adafruit_adaf_ef9673`
<!-- block-examples:end -->
