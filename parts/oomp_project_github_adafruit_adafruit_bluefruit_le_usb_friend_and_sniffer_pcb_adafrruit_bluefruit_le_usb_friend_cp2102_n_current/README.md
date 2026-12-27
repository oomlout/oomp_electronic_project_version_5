# Adafrruit Bluefruit LE USB Friend CP2102N

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafrruit_bluefruit_le_usb_friend_cp2102_n_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

OOMP matched **20 of 26 eligible references (76.9%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 35 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C8 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4, C5, C6 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4, D5 | 2 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED3 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED4 | 1 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R7 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R6 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW2 | EG1213 | EG1390 | No supported OOMP component family could be inferred. |
| U1 | MDBT40 | BLE_MODULE_RAYTAC_MDBT40 | No supported OOMP component family could be inferred. |
| U3 | CP210x | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| X1 | USB-A | USB_A-THM | No supported OOMP component family could be inferred. |
| Y1 | DNC | CRYSTAL_CYL_2X6MM_SMT | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-LE-USB-Friend-and-Sniffer-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafrruit_bluefruit_le_usb_friend_cp2102_n_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [bluetooth_usb](../../navigation/board_pattern/radio/bluetooth_usb/README.md) / [adafruit](../../navigation/board_pattern/radio/bluetooth_usb/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafrruit Bluefruit LE USB Friend CP2102 N modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Test](#test-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/indicator/activity/adafruit/adaf_3b9910/README.md) | [LED4 BLUE](https://oom.lt/electronic_led_0805_blue) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_3b9910_b2](../../navigation/functional_block/indicator/activity/adafruit/adaf_3b9910_b2/README.md) | [LED3 RED](https://oom.lt/electronic_led_0805_red) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_3b9910_b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_3b9910_b3/README.md) | [D4 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_3b9910_b4](../../navigation/functional_block/indicator/activity/adafruit/adaf_3b9910_b4/README.md) | [D5 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_3b9910/README.md) | [U2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_3b9910/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_3b9910_b19](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_3b9910_b19/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_3b9910_b20](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_3b9910_b20/README.md) | [C8 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/analog/capacitor/adafruit/adaf_3b9910/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_3b9910_b7](../../navigation/functional_block/analog/capacitor/adafruit/adaf_3b9910_b7/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_3b9910/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_3b9910_b9](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_3b9910_b9/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_3b9910_b10](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_3b9910_b10/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_3b9910_b11](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_3b9910_b11/README.md) | [R8 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Crystal option](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_option](../../navigation/functional_block/clock/crystal_option/README.md) / [adafruit](../../navigation/functional_block/clock/crystal_option/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/clock/crystal_option/adafruit/adaf_3b9910/README.md) | Y1 DNC (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Mdbt40](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [mdbt40](../../navigation/functional_block/communication/radio/mdbt40/README.md) / [adafruit](../../navigation/functional_block/communication/radio/mdbt40/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/communication/radio/mdbt40/adafruit/adaf_3b9910/README.md) | U1 MDBT40 (unmatched) |
| [B14 · Cp210x](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp210x](../../navigation/functional_block/communication/usb_uart/cp210x/README.md) / [adafruit](../../navigation/functional_block/communication/usb_uart/cp210x/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/communication/usb_uart/cp210x/adafruit/adaf_3b9910/README.md) | U3 CP210x (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/connector/usb/adafruit/adaf_3b9910/README.md) | X1 USB-A (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/input/switch/adafruit/adaf_3b9910/README.md) | SW2 EG1213 (unmatched) |
| [B17 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_3b9910_b17](../../navigation/functional_block/input/switch/adafruit/adaf_3b9910_b17/README.md) | SW1 KMR2 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_3b9910](../../navigation/functional_block/test/contact/adafruit/adaf_3b9910/README.md) | TP1 TESTPOINTROUND2MM (unmatched) |
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_3b9910_b22](../../navigation/functional_block/test/contact/adafruit/adaf_3b9910_b22/README.md) | TP2 TESTPOINTROUND2MM (unmatched) |
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_3b9910_b23](../../navigation/functional_block/test/contact/adafruit/adaf_3b9910_b23/README.md) | TP3 TESTPOINTROUND2MM (unmatched) |
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_3b9910_b24](../../navigation/functional_block/test/contact/adafruit/adaf_3b9910_b24/README.md) | TP4 TESTPOINTROUND2MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Bridge TXD and RTS reach RXD and CTS on the module side. Y1 is marked DNC. The CP210x value and CP2104 symbol do not settle the CP2102N suffix.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 130 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

CP2102N title versus CP2104 symbol and CP210x value on U3. Verify fitted device.
<!-- catalogue-blocks:end -->
