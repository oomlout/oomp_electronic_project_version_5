# Adafruit Ultimate GPS USB-C

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 30 eligible references (76.7%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 35 footprints. The last render placed 15 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C7 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4, C5, C6 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3, D4 | 2 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R4, R5 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R7 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$8, U$9, U$35, U$36 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| U$20 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | CR1220 | CR1220 | No supported OOMP component family could be inferred. |
| D2 | CUS520 | SOD-323 | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| U1 | FGPMMOPA6H | FGPMMOPA6H | No supported OOMP component family could be inferred. |
| U2 | AP2112-3.3K | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | CP210X | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| X2 | USB Type C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **141 DRC violations** (27 errors and 114 warnings) and **80 unconnected items**. 11 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Ultimate-GPS)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gnss](../../navigation/board_pattern/gnss/README.md) / [usb](../../navigation/board_pattern/gnss/usb/README.md) / [adafruit](../../navigation/board_pattern/gnss/usb/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Ultimate GPS USB C modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · GNSS backup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [adafruit](../../navigation/functional_block/battery/backup/adafruit/README.md) / [adaf_f05798](../../navigation/functional_block/battery/backup/adafruit/adaf_f05798/README.md) | B1 CR1220 (unmatched) · [D2 CUS520](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/indicator/activity/adafruit/adaf_53b5b4/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_53b5b4_b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_53b5b4_b3/README.md) | [D3 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_53b5b4_b4](../../navigation/functional_block/indicator/activity/adafruit/adaf_53b5b4_b4/README.md) | [D4 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · AP2112-3.3K](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/adaf_53b5b4/README.md) | U2 AP2112-3.3K (unmatched) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_aee917](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_aee917/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_29f99e](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_29f99e/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_53b5b4/README.md) | FB1 Ferrite (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/analog/capacitor/adafruit/adaf_53b5b4/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_53b5b4_b7](../../navigation/functional_block/analog/capacitor/adafruit/adaf_53b5b4_b7/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_53b5b4/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_53b5b4_b9](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_53b5b4_b9/README.md) | [R8 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_b60507_b12](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_b60507_b12/README.md) | [R6 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_b60507_b13](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_b60507_b13/README.md) | [R7 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Fgpmmopa6h](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gnss](../../navigation/functional_block/communication/gnss/README.md) / [fgpmmopa6h](../../navigation/functional_block/communication/gnss/fgpmmopa6h/README.md) / [adafruit](../../navigation/functional_block/communication/gnss/fgpmmopa6h/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/communication/gnss/fgpmmopa6h/adafruit/adaf_53b5b4/README.md) | U1 FGPMMOPA6H (unmatched) |
| [B13 · Cp210x](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp210x](../../navigation/functional_block/communication/usb_uart/cp210x/README.md) / [adafruit](../../navigation/functional_block/communication/usb_uart/cp210x/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/communication/usb_uart/cp210x/adafruit/adaf_53b5b4/README.md) | U3 CP210X (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Coaxial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [adafruit](../../navigation/functional_block/connector/coaxial/adafruit/README.md) / [adaf_f05798](../../navigation/functional_block/connector/coaxial/adafruit/adaf_f05798/README.md) | [U$20 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |
| [B15 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/connector/header/adafruit/adaf_53b5b4/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B16 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/connector/usb/adafruit/adaf_53b5b4/README.md) | [X2 USB Type C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 EX_ANT reaches U$20. U3 TXD feeds GPS_RX, RXD takes GPS_TX and RI receives 1PPS. VBUS_DET uses R9 and R8.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 110 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
