# Adafruit RP2040 Tester Brains rev A

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **28 of 44 eligible references (63.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 48 footprints. The last render placed 23 component models. Check model coverage for SW2, VR1, CB1, X1, IC1, JP1, X3, Q2, Q1, SW1, TFT1, X2. The match total includes 5 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C7, C8, C9 | 9 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q3, Q4, Q5 | 3 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R7, R8, R9 | 4 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SP1 | 1 | [`mechanical_mounting_hole_1_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| U$7, U$8, U$9, U$10 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CB1 | PICOWBELL_DUALSMT | PICOWBELL_DUALSMT | Component family was inferred, but package size was not. |
| IC1 | WS2811-SOP8 | SO08-SKINNYPADS | No supported OOMP component family could be inferred. |
| JP1 | 16x2 LCD | 2X20_SMT_MALE | No supported OOMP component family could be inferred. |
| Q1 | DMG34x5 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q2 | DMG34x5 | SOT23-WIDE | Component family was inferred, but package size was not. |
| SW1 | 12mm SMT | B3F-40XX-SMT | No supported OOMP component family could be inferred. |
| SW2 | DPDT SLIDE | EG1390 | No supported OOMP component family could be inferred. |
| TFT1 | DISP_LCD_ST7789_1.9IN_SS | TFT_1.9IN_170X320_30P_SS | No supported OOMP component family could be inferred. |
| TP1 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP2 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP3 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP4 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| VR1 | 10K Trimmer | TRIMPOT_BOURNS_TC33X-2 | No supported OOMP component family could be inferred. |
| X1 | USB A | USB_HOST-SMT | No supported OOMP component family could be inferred. |
| X2 | MicroSD | MICROSD | No supported OOMP component family could be inferred. |
| X3 | TESTER_PROGCABLE_FLIP | FPC_0.5MM_18PIN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **235 DRC violations** (62 errors and 173 warnings) and **68 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/RP2040-Based-Tester-Brains-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programmer](../../navigation/board_pattern/programmer/README.md) / [test_fixture](../../navigation/board_pattern/programmer/test_fixture/README.md) / [example_0001](../board_pattern_programmer_test_fixture/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit RP2040 Tester Brains modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0184/README.md) · [SPI](../interface_digital_spi/example/example_0069/README.md) · [UART](../interface_digital_uart/example/example_0088/README.md) · [USB data](../interface_digital_usb/example/example_0062/README.md) · [SWD](../interface_programming_swd/example/example_0026/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0053/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0050/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0161/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0055/README.md) |

[Load switch](#circuit-1) | [Voltage divider](#circuit-2) | [Backlight](#circuit-3) | [Display](#circuit-4) | [I²C · JST SH](#circuit-5) | [Sew tabs](#circuit-6) | [Panel](#circuit-7) | [LED](#circuit-8) | [Buzzer](#circuit-9) | [Pullup](#circuit-10) | [Pico](#circuit-11) | [USB](#circuit-12) | [Switch](#circuit-13) | [Removable](#circuit-14) | [VBAT rail bypass](#circuit-15) | [3.3V rail bypass](#circuit-16) | [VUSB rail bypass](#circuit-17) | [+5V rail bypass](#circuit-18) | [Debug port](#circuit-19) | [Reset](#circuit-20)

<a name="circuit-1"></a>
### Load switch · 2 × DMG34x5

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Load switch · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0002](../functional_block_power_supply_load_switch/example/example_0002/README.md) | Q1 DMG34x5 (unmatched) · [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Load switch · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0003](../functional_block_power_supply_load_switch/example/example_0003/README.md) | Q2 DMG34x5 (unmatched) · [Q4 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Voltage divider · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Voltage divider · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_divider](../../navigation/functional_block/power_supply/voltage_divider/README.md) / [example_0001](../functional_block_power_supply_voltage_divider/example/example_0001/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Backlight · Q5 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Backlight · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0008](../functional_block_drive_backlight/example/example_0008/README.md) | [Q5 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R6 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [R7 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [R8 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [R9 27](https://oom.lt/electronic_resistor_0603_27_ohm) |

<a name="circuit-4"></a>
### Display · JP1 · 16x2 LCD

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Display · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [display](../../navigation/functional_block/connector/display/README.md) / [example_0001](../functional_block_connector_display/example/example_0001/README.md) | JP1 16x2 LCD (unmatched) · VR1 10K Trimmer (unmatched) |

<a name="circuit-5"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0039](../functional_block_connector_i2c_stemma_qt/example/example_0039/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP8 HEADER-1X12OVAL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-6"></a>
### Sew tabs · TP1 · SEWTAP_SMTNUTM3

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Sew tabs · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0004](../functional_block_connector_sew_tab/example/example_0004/README.md) | TP1 SEWTAP_SMTNUTM3 (unmatched) · TP2 SEWTAP_SMTNUTM3 (unmatched) · TP3 SEWTAP_SMTNUTM3 (unmatched) · TP4 SEWTAP_SMTNUTM3 (unmatched) |

<a name="circuit-7"></a>
### Panel · TFT1 · DISP_LCD_ST7789_1.9IN_SS

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Panel · TFT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [st778919](../../navigation/functional_block/display/panel/st778919/README.md) / [example_0001](../functional_block_display_panel_st778919/example/example_0001/README.md) | TFT1 DISP_LCD_ST7789_1.9IN_SS (unmatched) |

<a name="circuit-8"></a>
### LED · IC1 · WS2811-SOP8

| Circuit and taxonomy | Components |
|---|---|
| [B9 · LED · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [led](../../navigation/functional_block/drive/led/README.md) / [example_0001](../functional_block_drive_led/example/example_0001/README.md)<br>↳ Local bypass · C2 10uF · 3.3V to GND | IC1 WS2811-SOP8 (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-9"></a>
### Buzzer · SP1 · SPEAKER/PS12

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Buzzer · SP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0001](../functional_block_audio_buzzer/example/example_0001/README.md) | [SP1 SPEAKER/PS12](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) |

<a name="circuit-10"></a>
### Pullup · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Pullup · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0011](../functional_block_configuration_pullup/example/example_0011/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-11"></a>
### Pico · CB1 · PICOWBELL_DUALSMT

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Pico · CB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [pico](../../navigation/functional_block/connector/pico/README.md) / [example_0001](../functional_block_connector_pico/example/example_0001/README.md) | CB1 PICOWBELL_DUALSMT (unmatched) |

<a name="circuit-12"></a>
### USB · X1 · USB A

| Circuit and taxonomy | Components |
|---|---|
| [B13 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0024](../functional_block_connector_usb/example/example_0024/README.md) | X1 USB A (unmatched) |

<a name="circuit-13"></a>
### Switch · SW2 · DPDT SLIDE

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0090](../functional_block_input_switch/example/example_0090/README.md) | SW2 DPDT SLIDE (unmatched) |

<a name="circuit-14"></a>
### Removable · X2 · MicroSD

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Removable · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0010](../functional_block_memory_removable/example/example_0010/README.md) | X2 MicroSD (unmatched) |

<a name="circuit-15"></a>
### VBAT rail bypass · C1 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · VBAT rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0240](../functional_block_power_supply_bypass/example/example_0240/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-16"></a>
### 3.3V rail bypass · 4 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B21 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-17"></a>
### VUSB rail bypass · C4 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · VUSB rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0241](../functional_block_power_supply_bypass/example/example_0241/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-18"></a>
### +5V rail bypass · 2 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · +5V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B23 · +5V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-19"></a>
### Debug port · X3 · TESTER_PROGCABLE_FLIP

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Debug port · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0002](../functional_block_programming_debug_port/example/example_0002/README.md) | X3 TESTER_PROGCABLE_FLIP (unmatched) |

<a name="circuit-20"></a>
### Reset · SW1 · 12mm SMT

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b4cf7&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0015](../functional_block_programming_reset/example/example_0015/README.md) | SW1 12mm SMT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CB1 is a carrier footprint. X3 exposes target SWD, UART, reset, two buses and VMEAS. Q1 and Q2 switch separate VUSB and VBAT rails. JP1 shares the display control and four data lines with TFT1. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 280 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP8](oomp_normalized/presentation/functional_blocks.html#B6) | I2C, UART and SWD | Use the serial pairs or SWCLK, SWDIO and target reset. GPIO28, VMEAS and the supply contacts share this header. |
<!-- catalogue-blocks:end -->
