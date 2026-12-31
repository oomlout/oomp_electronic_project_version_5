# USB-C Power Delivery Adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **22 of 99 eligible references (22.2%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 123 other references. The PCB contains 124 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D3, D4, D6, D7, D8, D9 | 6 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R8, R10, R11, R21 | 4 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R19, R25 | 2 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R23, R24 | 2 | [`electronic_resistor_0402_15000_ohm`](https://oom.lt/electronic_resistor_0402_15000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R27, R41 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R28 | 1 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R30 | 1 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R33 | 1 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R34 | 1 | [`electronic_resistor_0402_1200_ohm`](https://oom.lt/electronic_resistor_0402_1200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C2 | C_4u7_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C3 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C4 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C5 | C_33n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C6 | C_100n_50V_X8L_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 50V, X8L. |
| C7 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C8 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C9 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C10 | C_100n_50V_X8L_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 50V, X8L. |
| C11 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C15 | C_100n_50V_X8L_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 50V, X8L. |
| C16 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C17 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C18 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C19 | C_100n_50V_X8L_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 50V, X8L. |
| C20 | C_47u_25V_1206 | antmicro-footprints:C_1206_3216Metric | Check the additional ratings 25V. |
| C21 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C22 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C23 | C_100n_50V_X8L_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 50V, X8L. |
| C24 | C_100n_50V_X8L_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 50V, X8L. |
| C25 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C26 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C27 | C_4u7_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C28 | C_100n_50V_X8L_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 50V, X8L. |
| C29 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C30 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C31 | C_47u_25V_1206 | antmicro-footprints:C_1206_3216Metric | Check the additional ratings 25V. |
| C32 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C33 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C34 | C_47u_25V_1206 | antmicro-footprints:C_1206_3216Metric | Check the additional ratings 25V. |
| C35 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C36 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C37 | C_47u_25V_1206 | antmicro-footprints:C_1206_3216Metric | Check the additional ratings 25V. |
| C38 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C39 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C40 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C41 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C42 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C43 | C_Pol_150u_30V_Vishay-T59-EE | antmicro-footprints:C_Pol_Vishay-T59-EE | Component family was inferred, but package size was not. |
| C44 | C_Pol_150u_30V_Vishay-T59-EE | antmicro-footprints:C_Pol_Vishay-T59-EE | Component family was inferred, but package size was not. |
| D1 | PMEG6002EJ,115 | antmicro-footprints:D_SOD-323F | Component family was inferred, but package size was not. |
| D2 | AXGD10402KR | antmicro-footprints:D_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| D5 | SZSMF4L12AT3G | antmicro-footprints:SOD-123FL | Component family was inferred, but package size was not. |
| FB1 | FB_10Z_10A_WE-MPSB_1206 | antmicro-footprints:FB_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| J1 | USB-C_GCT_USB4105-GF-A | antmicro-footprints:USB-C_Receptacle_GCT_USB4105-GF-A | Component family was inferred, but package size was not. |
| J2 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| J3 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| J4 | Molex_Nano-Fit_1x2_1053131202 | antmicro-footprints:Conn_Molex_Nano-Fit_1x2_1053131102 | Component family was inferred, but package size was not. |
| L1 | L_4u7_14.6A_Abracon-Q8080 | antmicro-footprints:L_Abracon_ASPIAIG-Q8080 | No supported OOMP component family could be inferred. |
| L2 | L_3u3_2.5A_1008 | antmicro-footprints:L_1008_2520Metric | No supported OOMP component family could be inferred. |
| L3 | L_3u3_2.5A_1008 | antmicro-footprints:L_1008_2520Metric | No supported OOMP component family could be inferred. |
| MP1 | MP_Pad3.5mm_Drill2.2mm | antmicro-footprints:MP_Pad3.5mm_Drill2.2mm | No supported OOMP component family could be inferred. |
| Q1 | SQS401EN-T1_BE3 | antmicro-footprints:Vishay_PowerPAK_1212-8_Single | Component family was inferred, but package size was not. |
| R1 | R_3k16_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R2 | R_5k23_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R3 | R_4k7_0603 | antmicro-footprints:R_0603_1608Metric | Review the reported pin or net disagreement. |
| R5 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R6 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R9 | R_158k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R12 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R13 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R14 | R_3R3_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R17 | R_140k_0.1%_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R18 | R_10k_0.1%_0402 | antmicro-footprints:R_0402_1005Metric | Check the additional ratings 0.1%. |
| R20 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R22 | R_22k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R26 | R_470_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R29 | R_470_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| U1 | STUSB4500_QFN | antmicro-footprints:QFN-24-1EP_4x4mm_P0.5_EP2.1x2.1mm | No supported OOMP component family could be inferred. |
| U2 | SIC477ED-T1-GE3 | antmicro-footprints:SIC47XED-T1-GE3 | No supported OOMP component family could be inferred. |
| U3 | AP62301Z6-7 | antmicro-footprints:SOT-563 | No supported OOMP component family could be inferred. |
| U4 | AP62301Z6-7 | antmicro-footprints:SOT-563 | No supported OOMP component family could be inferred. |
| U5 | TVS2200DRVR | antmicro-footprints:WSON-6-1EP_2x2mm_P0.65mm | No supported OOMP component family could be inferred. |
| U6 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U7 | TVS2200DRVR | antmicro-footprints:WSON-6-1EP_2x2mm_P0.65mm | No supported OOMP component family could be inferred. |
| U8 | TVS2200DRVR | antmicro-footprints:WSON-6-1EP_2x2mm_P0.65mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/usb-c-power-adapter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [usb_pd](../../navigation/board_pattern/power/converter/usb_pd/README.md) / [example_0004](../board_pattern_power_converter_usb_pd/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="USB-C Power Delivery Adapter modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1033/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0480/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0280/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0839/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0936/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0834/README.md) |

[USB-C input](#circuit-1) | [PD negotiation](#circuit-2) | [VBUS switch](#circuit-3) | [Configuration bus](#circuit-4) | [12 V stage](#circuit-5) | [5 V stage](#circuit-6) | [3.3 V stage](#circuit-7) | [Protected output](#circuit-8) | [Low-voltage header](#circuit-9) | [Supply indicators](#circuit-10) | [Power delivery status](#circuit-11) | [Test access](#circuit-12) | [Mounting pad](#circuit-13)

<a name="circuit-1"></a>
### USB-C input · J1 · USB-C_GCT_USB4105-GF-A

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB-C input · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [type_c](../../navigation/functional_block/connector/usb/type_c/README.md) / [example_0006](../functional_block_connector_usb_type_c/example/example_0006/README.md) | J1 USB-C_GCT_USB4105-GF-A (unmatched) · U5 TVS2200DRVR (unmatched) · U7 TVS2200DRVR (unmatched) · U8 TVS2200DRVR (unmatched) · [C11 C_1u_25V_0402](https://oom.lt/electronic_capacitor_0402_1_micro_farad) (candidate) · [C27 C_4u7_25V_0402](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) (candidate) |

<a name="circuit-2"></a>
### PD negotiation · U1 · STUSB4500_QFN

| Circuit and taxonomy | Components |
|---|---|
| [B2 · PD negotiation · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [usb_pd](../../navigation/functional_block/power_supply/usb_pd/README.md) / [example_0001](../functional_block_power_supply_usb_pd/example/example_0001/README.md) | U1 STUSB4500_QFN (unmatched) · [R3 R_4k7_0603](https://oom.lt/electronic_resistor_0603_4700_ohm) (candidate) · [R4 R_10k_0402](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R19 R_470R_0402](https://oom.lt/electronic_resistor_0402_470_ohm) · [R20 R_1k_0402](https://oom.lt/electronic_resistor_0402_1000_ohm) (candidate) · [C7 C_10u_0805_35V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) (candidate) · [C8 C_1u_25V_0402](https://oom.lt/electronic_capacitor_0402_1_micro_farad) (candidate) · [C9 C_1u_25V_0402](https://oom.lt/electronic_capacitor_0402_1_micro_farad) (candidate) · D1 PMEG6002EJ,115 (unmatched) |

<a name="circuit-3"></a>
### VBUS switch · Q1 · SQS401EN-T1_BE3

| Circuit and taxonomy | Components |
|---|---|
| [B3 · VBUS switch · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0038](../functional_block_power_supply_load_switch/example/example_0038/README.md) | Q1 SQS401EN-T1_BE3 (unmatched) · [R21 R_100k_0402](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R22 R_22k_0402](https://oom.lt/electronic_resistor_0402_22000_ohm) (candidate) · [R33 R_100R_0402](https://oom.lt/electronic_resistor_0402_100_ohm) · [C19 C_100n_50V_X8L_0402](https://oom.lt/electronic_capacitor_0402_100_nano_farad) (candidate) |

<a name="circuit-4"></a>
### Configuration bus · J2 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Configuration bus · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0205](../functional_block_connector_i2c_qwiic/example/example_0205/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | J2 JST_SH_1x4_SM04B-SRSS-TB-LF-SN (unmatched) · R31 R_4k7_0402 (unmatched) · R32 R_4k7_0402 (unmatched) · R38 R_0R_0402 (unmatched) · U6 TPD4E02B04DQA (unmatched) · [C28 C_100n_50V_X8L_0402](https://oom.lt/electronic_capacitor_0402_100_nano_farad) (candidate) |

<a name="circuit-5"></a>
### 12 V stage · U2 · SIC477ED-T1-GE3

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 12 V stage · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [example_0003](../functional_block_power_supply_switching_converter_buck/example/example_0003/README.md) | U2 SIC477ED-T1-GE3 (unmatched) · L1 L_4u7_14.6A_Abracon-Q8080 (unmatched) · FB1 FB_10Z_10A_WE-MPSB_1206 (unmatched) · FB2 FB_10Z_10A_WE-MPSB_1206 (unmatched) · [C1 C_1u_25V_0402](https://oom.lt/electronic_capacitor_0402_1_micro_farad) (candidate) · [C2 C_4u7_25V_0402](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) (candidate) · [C3 C_10u_0805_35V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) (candidate) · [C4 C_10u_0805_35V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) (candidate) · [C5 C_33n_0402](https://oom.lt/electronic_capacitor_0402_33_nano_farad) (candidate) · [C6 C_100n_50V_X8L_0402](https://oom.lt/electronic_capacitor_0402_100_nano_farad) (candidate) · [C10 C_100n_50V_X8L_0402](https://oom.lt/electronic_capacitor_0402_100_nano_farad) (candidate) · C12 C_1n2_50V_0402 (unmatched) · C13 C_270p_25V_0402 (unmatched) · C14 C_1n2_50V_0402 (unmatched) · [C15 C_100n_50V_X8L_0402](https://oom.lt/electronic_capacitor_0402_100_nano_farad) (candidate) · [C16 C_10u_0805_35V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) (candidate) · [C17 C_22u_25V_0805](https://oom.lt/electronic_capacitor_0805_22_micro_farad) (candidate) · [C18 C_22u_25V_0805](https://oom.lt/electronic_capacitor_0805_22_micro_farad) (candidate) · [C20 C_47u_25V_1206](https://oom.lt/electronic_capacitor_1206_47_micro_farad) (candidate) · [C29 C_22u_25V_0805](https://oom.lt/electronic_capacitor_0805_22_micro_farad) (candidate) · [C30 C_22u_25V_0805](https://oom.lt/electronic_capacitor_0805_22_micro_farad) (candidate) · [C31 C_47u_25V_1206](https://oom.lt/electronic_capacitor_1206_47_micro_farad) (candidate) · [C32 C_22u_25V_0805](https://oom.lt/electronic_capacitor_0805_22_micro_farad) (candidate) · [C33 C_22u_25V_0805](https://oom.lt/electronic_capacitor_0805_22_micro_farad) (candidate) · [C34 C_47u_25V_1206](https://oom.lt/electronic_capacitor_1206_47_micro_farad) (candidate) · [C35 C_22u_25V_0805](https://oom.lt/electronic_capacitor_0805_22_micro_farad) (candidate) · [C36 C_22u_25V_0805](https://oom.lt/electronic_capacitor_0805_22_micro_farad) (candidate) · [C37 C_47u_25V_1206](https://oom.lt/electronic_capacitor_1206_47_micro_farad) (candidate) · [C38 C_22u_25V_0805](https://oom.lt/electronic_capacitor_0805_22_micro_farad) (candidate) · [C39 C_22u_25V_0805](https://oom.lt/electronic_capacitor_0805_22_micro_farad) (candidate) · C43 C_Pol_150u_30V_Vishay-T59-EE (unmatched) · C44 C_Pol_150u_30V_Vishay-T59-EE (unmatched) · D2 AXGD10402KR (unmatched) · [R5 R_2k_0402](https://oom.lt/electronic_resistor_0402_2000_ohm) (candidate) · [R6 R_0R_0402](https://oom.lt/electronic_resistor_0402_0_ohm) (candidate) · R7 R_68k_0402 (unmatched) · [R8 R_100k_0402](https://oom.lt/electronic_resistor_0402_100000_ohm) · R9 R_158k_0402 (unmatched) · [R12 R_0R_0402](https://oom.lt/electronic_resistor_0402_0_ohm) (candidate) · [R13 R_100k_0402](https://oom.lt/electronic_resistor_0402_100000_ohm) (candidate) · R14 R_3R3_0402 (unmatched) · R15 R_8k66_0402 (unmatched) · R16 R_316k_0402 (unmatched) · R17 R_140k_0.1%_0402 (unmatched) · [R18 R_10k_0.1%_0402](https://oom.lt/electronic_resistor_0402_10000_ohm) (candidate) |

<a name="circuit-6"></a>
### 5 V stage · U3 · AP62301Z6-7

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · 5 V stage · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [example_0004](../functional_block_power_supply_switching_converter_buck/example/example_0004/README.md) | U3 AP62301Z6-7 (unmatched) · L2 L_3u3_2.5A_1008 (unmatched) · [C21 C_10u_25V_0603](https://oom.lt/electronic_capacitor_0603_10_micro_farad) (candidate) · [C23 C_100n_50V_X8L_0402](https://oom.lt/electronic_capacitor_0402_100_nano_farad) (candidate) · [C25 C_10u_25V_0603](https://oom.lt/electronic_capacitor_0603_10_micro_farad) (candidate) · [R10 R_100k_0402](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R23 R_15k_0402](https://oom.lt/electronic_resistor_0402_15000_ohm) · R2 R_5k23_0402 (unmatched) · [R41 R_1k_0402](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-7"></a>
### 3.3 V stage · U4 · AP62301Z6-7

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · 3.3 V stage · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [example_0005](../functional_block_power_supply_switching_converter_buck/example/example_0005/README.md) | U4 AP62301Z6-7 (unmatched) · L3 L_3u3_2.5A_1008 (unmatched) · [C22 C_10u_25V_0603](https://oom.lt/electronic_capacitor_0603_10_micro_farad) (candidate) · [C24 C_100n_50V_X8L_0402](https://oom.lt/electronic_capacitor_0402_100_nano_farad) (candidate) · [C26 C_10u_25V_0603](https://oom.lt/electronic_capacitor_0603_10_micro_farad) (candidate) · [R11 R_100k_0402](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R24 R_15k_0402](https://oom.lt/electronic_resistor_0402_15000_ohm) · R1 R_3k16_0402 (unmatched) · [R27 R_1k_0402](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-8"></a>
### Protected output · J4 · Molex_Nano-Fit_1x2_1053131202

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Protected output · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0038](../functional_block_connector_power/example/example_0038/README.md) | J4 Molex_Nano-Fit_1x2_1053131202 (unmatched) · [F1 F_7A_1206](https://oom.lt/electronic_fuse_1206_resettable) · D5 SZSMF4L12AT3G (unmatched) · [C40 C_1u_25V_0402](https://oom.lt/electronic_capacitor_0402_1_micro_farad) (candidate) |

<a name="circuit-9"></a>
### Low-voltage header · J3 · 4 pads · 1 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Low-voltage header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0039](../functional_block_connector_power/example/example_0039/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [sh](../../navigation/functional_block/connector/power/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/power/jst/sh/1_mm/README.md) | J3 JST_SH_1x4_SM04B-SRSS-TB-LF-SN (unmatched) · [C41 C_1u_25V_0402](https://oom.lt/electronic_capacitor_0402_1_micro_farad) (candidate) · [C42 C_1u_25V_0402](https://oom.lt/electronic_capacitor_0402_1_micro_farad) (candidate) |

<a name="circuit-10"></a>
### Supply indicators · D3 · LED_G_0603_LG_L29K-G2J1-24-Z

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Supply indicators · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0382](../functional_block_indicator_status_power/example/example_0382/README.md) | [D3 LED_G_0603_LG_L29K-G2J1-24-Z](https://oom.lt/electronic_led_0603) · [R34 R_1k2_0402](https://oom.lt/electronic_resistor_0402_1200_ohm) · [D4 LED_G_0603_LG_L29K-G2J1-24-Z](https://oom.lt/electronic_led_0603) · [R28 R_2k2_0402](https://oom.lt/electronic_resistor_0402_2200_ohm) · [D8 LED_G_0603_LG_L29K-G2J1-24-Z](https://oom.lt/electronic_led_0603) · R29 R_470_0402 (unmatched) · [D9 LED_G_0603_LG_L29K-G2J1-24-Z](https://oom.lt/electronic_led_0603) · [R30 R_220R_0402](https://oom.lt/electronic_resistor_0402_220_ohm) |

<a name="circuit-11"></a>
### Power delivery status · D6 · LED_G_0603_LG_L29K-G2J1-24-Z

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power delivery status · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0431](../functional_block_indicator_status/example/example_0431/README.md) | [D6 LED_G_0603_LG_L29K-G2J1-24-Z](https://oom.lt/electronic_led_0603) · [R25 R_470R_0402](https://oom.lt/electronic_resistor_0402_470_ohm) · [D7 LED_G_0603_LG_L29K-G2J1-24-Z](https://oom.lt/electronic_led_0603) · R26 R_470_0402 (unmatched) |

<a name="circuit-12"></a>
### Test access · TP1 · TP_0.75mm_SMD

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Test access · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1247](../functional_block_test_contact/example/example_1247/README.md) | TP1 TP_0.75mm_SMD (unmatched) · TP2 TP_0.75mm_SMD (unmatched) · TP3 TP_0.75mm_SMD (unmatched) · TP4 TP_0.75mm_SMD (unmatched) · TP5 TP_0.75mm_SMD (unmatched) · TP6 TP_0.75mm_SMD (unmatched) · TP7 TP_0.75mm_SMD (unmatched) · TP8 TP_0.75mm_SMD (unmatched) · TP9 TP_0.75mm_SMD (unmatched) · TP10 TP_0.75mm_SMD (unmatched) · TP11 TP_0.75mm_SMD (unmatched) · TP12 TP_0.75mm_SMD (unmatched) · TP13 TP_0.75mm_SMD (unmatched) |

<a name="circuit-13"></a>
### Mounting pad · MP1 · MP_Pad3.5mm_Drill2.2mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Mounting pad · MP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [mechanical](../../navigation/functional_block/mechanical/README.md) / [mounting](../../navigation/functional_block/mechanical/mounting/README.md) / [example_0006](../functional_block_mechanical_mounting/example/example_0006/README.md) | MP1 MP_Pad3.5mm_Drill2.2mm (unmatched) |

### Circuit diagrams

[USB-C input](oomp_normalized/presentation/modules/B1.svg) · [PD negotiation](oomp_normalized/presentation/modules/B2.svg) · [VBUS switch](oomp_normalized/presentation/modules/B3.svg) · [Configuration bus](oomp_normalized/presentation/modules/B4.svg) · [12 V stage](oomp_normalized/presentation/modules/B5.svg) · [5 V stage](oomp_normalized/presentation/modules/B6.svg) · [3.3 V stage](oomp_normalized/presentation/modules/B7.svg) · [Protected output](oomp_normalized/presentation/modules/B8.svg) · [Low-voltage header](oomp_normalized/presentation/modules/B9.svg) · [Supply indicators](oomp_normalized/presentation/modules/B10.svg) · [Power delivery status](oomp_normalized/presentation/modules/B11.svg) · [Test access](oomp_normalized/presentation/modules/B12.svg) · [Mounting pad](oomp_normalized/presentation/modules/B13.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[I²C bus pull-up resistor](oomp_normalized/presentation/classifications/component_role_communication_i2c_bus_pull_up_resistor.svg) · [USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg)

[Source at 4d3e9e289a](https://github.com/antmicro/usb-c-power-adapter/tree/4d3e9e289a294f7953bf48dde6c96af8327a0611) · [Source manifest](../../config/part_details/oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 22 placements, 0 missing models and 0 placements to review. 77 footprints remain unmatched.

Original design from [antmicro/usb-c-power-adapter](https://github.com/antmicro/usb-c-power-adapter). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The STUSB4500 negotiates at J1. The DC converter sheet contains a 12 V stage and separate 5 V and 3.3 V converters. A protected two-pin output and a low-voltage header provide the external connections.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 334 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the selected PD profile, FB2 stuffing and regulator options before energizing. FB2 lies between VCC and +12V in the source. The CAD does not verify actual fitted options.
<!-- catalogue-blocks:end -->
