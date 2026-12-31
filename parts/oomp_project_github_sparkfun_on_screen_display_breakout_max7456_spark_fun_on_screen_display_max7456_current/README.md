# Hardware/SparkFun_On_Screen_Display-MAX7456

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_on_screen_display_breakout_max7456_spark_fun_on_screen_display_max7456_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 19 eligible references (68.4%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 24 footprints. The last render placed 9 component models. Check model coverage for U3, C7, J2, J1, Y2, C6. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C8 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0402_75_ohm`](https://oom.lt/electronic_resistor_0402_75_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$2, U$12, U$13, U$14 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C6 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| C7 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| J1 | POWER_JACKRCA_LOCK | RCA_LOCK | No supported OOMP component family could be inferred. |
| J2 | POWER_JACKRCA_LOCK | RCA_LOCK | No supported OOMP component family could be inferred. |
| U3 | MAX7456 | TSSOP28 | No supported OOMP component family could be inferred. |
| Y2 | 27MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/On_Screen_Display_Breakout-MAX7456)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6adaf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_on_screen_display_breakout_max7456_spark_fun_on_screen_display_max7456_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [video_overlay](../../navigation/board_pattern/display/video_overlay/README.md) / [example_0001](../board_pattern_display_video_overlay/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun On Screen Display MAX7456 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0884/README.md) |

[Crystal](#circuit-1) | [Video input](#circuit-2) | [Video overlay](#circuit-3) | [SPI header](#circuit-4) | [Test contacts](#circuit-5)

<a name="circuit-1"></a>
### Crystal · Y2 · 27MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Y2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6adaf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0194](../functional_block_clock_crystal/example/example_0194/README.md) | Y2 27MHz (unmatched) · [C4 22pf](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [C5 22pf](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |

<a name="circuit-2"></a>
### Video input · 2 × POWER_JACKRCA_LOCK

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Video input · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6adaf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0451](../functional_block_connector_contact/example/example_0451/README.md) | J2 POWER_JACKRCA_LOCK (unmatched) · [R2 75](https://oom.lt/electronic_resistor_0402_75_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B3 · Video output · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6adaf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0452](../functional_block_connector_contact/example/example_0452/README.md) | J1 POWER_JACKRCA_LOCK (unmatched) · [R1 75](https://oom.lt/electronic_resistor_0402_75_ohm) · C6 47uF (unmatched) · C7 47uF (unmatched) |

<a name="circuit-3"></a>
### Video overlay · U3 · MAX7456

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Video overlay · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6adaf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [video_overlay](../../navigation/functional_block/display/video_overlay/README.md) / [max7456](../../navigation/functional_block/display/video_overlay/max7456/README.md) / [example_0001](../functional_block_display_video_overlay_max7456/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · 5V to GND<br>↳ Local bypass · C2 0.1uF · 5V to GND<br>↳ Local bypass · C3 0.1uF · 5V to GND | U3 MAX7456 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-4"></a>
### SPI header · JP1 · 11 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6adaf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2939](../functional_block_connector_header/example/example_2939/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 M11PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

<a name="circuit-5"></a>
### Test contacts · 2 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Test contacts · V_IN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6adaf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1162](../functional_block_test_contact/example/example_1162/README.md) | V_IN0 TEST-POINT3X5 (unmatched) |
| [B7 · Test contacts · V_OUT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6adaf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1163](../functional_block_test_contact/example/example_1163/README.md) | V_OUT0 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 VIN receives J2 through C8. VOUT and SAG use separate capacitors sharing the R1 output node to J1. J1 and J2 PWR labels are video signals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Video overlay SPI | SCK, DIN, DOUT and CS reach U3. CLKOUT, LOS, RESET, HSYNC and VSYNC are separate controls and timing lines. |
<!-- catalogue-blocks:end -->
