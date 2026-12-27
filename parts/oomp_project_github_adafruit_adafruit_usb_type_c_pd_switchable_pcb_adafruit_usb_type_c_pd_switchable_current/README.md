# Adafruit USB Type C PD Switchable

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_type_c_pd_switchable_pcb_adafruit_usb_type_c_pd_switchable_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_type_c_pd_switchable_pcb_adafruit_usb_type_c_pd_switchable_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **18 of 27 eligible references (66.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 53 footprints. The last render placed 14 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R8, R9 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0402_10_ohm`](https://oom.lt/electronic_resistor_0402_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0402_18000_ohm`](https://oom.lt/electronic_resistor_0402_18000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2, U$13, U$16 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| DIP1 | DIPSWITCH_6PIN | DIPSWITCH_6PIN_1.27 | Component family was inferred, but package size was not. |
| Q1 | AONR21307 | POWERDI3333 | Component family was inferred, but package size was not. |
| R1 | 6K | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 49.9K | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 14K | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| R10 | 49.9K | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| X1 | USB Type C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| X3 | HUSB238 | DFN10_3X3MM | No supported OOMP component family could be inferred. |
| X4 | 3.5mm 2p | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **164 DRC violations** (46 errors and 118 warnings) and **25 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-USB-Type-C-PD-Switchable-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_type_c_pd_switchable_pcb_adafruit_usb_type_c_pd_switchable_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [usb_pd](../../navigation/board_pattern/power_converter/usb_pd/README.md) / [adafruit](../../navigation/board_pattern/power_converter/usb_pd/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit USB Type C PD Switchable modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Analog](#analog-blocks) | [Test](#test-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Voltage selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [voltage_select](../../navigation/functional_block/configuration/voltage_select/README.md) / [adafruit](../../navigation/functional_block/configuration/voltage_select/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/configuration/voltage_select/adafruit/adaf_5be84f/README.md) | DIP1 DIPSWITCH_6PIN (unmatched) · [R1 6K](https://oom.lt/electronic_resistor_0402_6000_ohm) (candidate) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R6 14K](https://oom.lt/electronic_resistor_0402_14000_ohm) (candidate) · [R7 18K](https://oom.lt/electronic_resistor_0402_18000_ohm) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/configuration/strap/adafruit/adaf_5be84f/README.md) | SJ6 SOLDERJUMPERCLOSED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Output switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/load_switch/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/power_supply/load_switch/adafruit/adaf_5be84f/README.md) | Q1 AONR21307 (unmatched) · [R4 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R5 49.9K](https://oom.lt/electronic_resistor_0402_49900_ohm) (candidate) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5be84f/README.md) | [C2 4.7uF](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5be84f/README.md) | [C3 4.7uF](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5be84f/README.md) | [C4 4.7uF](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_5be84f/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/connector/header/adafruit/adaf_5be84f/README.md) | [JP1 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5be84f_b11](../../navigation/functional_block/connector/header/adafruit/adaf_5be84f_b11/README.md) | [JP2 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B12 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/connector/terminal/adafruit/adaf_5be84f/README.md) | X4 3.5mm 2p (unmatched) |
| [B13 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/connector/usb/adafruit/adaf_5be84f/README.md) | [X1 USB Type C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/indicator/status/power/adafruit/adaf_5be84f/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R10 49.9K](https://oom.lt/electronic_resistor_0402_49900_ohm) (candidate) · SJ1 SOLDERJUMPERCLOSED (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_5be84f/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R9 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B8 · Husb238](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_pd](../../navigation/functional_block/communication/usb_pd/README.md) / [husb238](../../navigation/functional_block/communication/usb_pd/husb238/README.md) / [adafruit](../../navigation/functional_block/communication/usb_pd/husb238/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/communication/usb_pd/husb238/adafruit/adaf_5be84f/README.md) | X3 HUSB238 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/analog/capacitor/adafruit/adaf_5be84f/README.md) | [C1 1uF/50V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_5be84f/README.md) | [R3 10 ohm](https://oom.lt/electronic_resistor_0402_10_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be84f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/test/contact/adafruit/adaf_5be84f/README.md) | TP1 TESTPOINTROUND1.5MMNO (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X3 takes CC1 and CC2. Q1 switches VBUS to VOUT. JP2 exposes D+ and D-. SJ6 connects ISET to ground when closed.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 91 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
