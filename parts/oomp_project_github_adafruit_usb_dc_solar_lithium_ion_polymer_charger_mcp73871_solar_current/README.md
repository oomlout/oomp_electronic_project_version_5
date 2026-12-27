# MCP73871_Solar

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 28 eligible references (67.9%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 35 footprints. The last render placed 15 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHRG/LBO0 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| DONE0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1, JP2, JP3, JP4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R2 | 1 | [`electronic_resistor_0805_270000_ohm`](https://oom.lt/electronic_resistor_0805_270000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R12 | 2 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R8, R9, R10 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| RT2 | 1 | [`electronic_resistor_0805_150000_ohm`](https://oom.lt/electronic_resistor_0805_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT0 | JST_2PIN-SMT-RA | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |
| C4 | 4700uF/10V | E5-13 | Component family was inferred, but package size was not. |
| CN1 | DCIN | DCJACK_1.3MM_PTH | Component family was inferred, but package size was not. |
| CN4 | USBMINIB | USB-MINIB | Component family was inferred, but package size was not. |
| D1 | MBR120VLSFT1G | SOD-123 | Component family was inferred, but package size was not. |
| D2 | 0 ohm | R0805 | The component value could not be normalized into an OOMP ID. |
| IC1 | MCP73871 | QFN20_4MM | No supported OOMP component family could be inferred. |
| LOAD0 | JST_2PIN-SMT-RA | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |
| THERM0 | 10K | 0805-THM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **104 DRC violations** (50 errors and 54 warnings) and **26 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/USB-DC-Solar-Lithium-Ion-Polymer-charger)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [battery](../../navigation/board_pattern/battery/README.md) / [solar_charger](../../navigation/board_pattern/battery/solar_charger/README.md) / [adafruit](../../navigation/board_pattern/battery/solar_charger/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="MCP73871 Solar modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Battery](#battery-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/indicator/activity/adafruit/adaf_95d659/README.md) | [DONE0 GREEN](https://oom.lt/electronic_led_0805_green) · [R9 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_95d659_b2](../../navigation/functional_block/indicator/activity/adafruit/adaf_95d659_b2/README.md) | [CHRG/LBO0 ORANGE](https://oom.lt/electronic_led_0805) · [R8 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_95d659_b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_95d659_b3/README.md) | [PWR0 RED](https://oom.lt/electronic_led_0805_red) · [R10 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/analog/capacitor/adafruit/adaf_95d659/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_95d659_b5](../../navigation/functional_block/analog/capacitor/adafruit/adaf_95d659_b5/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B6 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/analog/diode/adafruit/adaf_95d659/README.md) | [D1 MBR120VLSFT1G](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_95d659/README.md) | [R12 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_95d659_b8](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_95d659_b8/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_95d659_b9](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_95d659_b9/README.md) | [R2 270K](https://oom.lt/electronic_resistor_0805_270000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_95d659_b10](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_95d659_b10/README.md) | [R11 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |
| [B11 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/analog/resistor/adafruit/adaf_95d659/README.md) | D2 0 ohm (unmatched) |
| [B12 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_95d659_b12](../../navigation/functional_block/analog/resistor/adafruit/adaf_95d659_b12/README.md) | THERM0 10K (unmatched) |
| [B13 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_95d659_b13](../../navigation/functional_block/analog/resistor/adafruit/adaf_95d659_b13/README.md) | [RT2 150K](https://oom.lt/electronic_resistor_0805_150000_ohm) |
| [B14 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_95d659_b14](../../navigation/functional_block/analog/resistor/adafruit/adaf_95d659_b14/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [adafruit](../../navigation/functional_block/battery/charger/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/battery/charger/adafruit/adaf_95d659/README.md) | IC1 MCP73871 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [barrel](../../navigation/functional_block/connector/barrel/README.md) / [adafruit](../../navigation/functional_block/connector/barrel/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/connector/barrel/adafruit/adaf_95d659/README.md) | CN1 DCIN (unmatched) |
| [B17 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/connector/battery/adafruit/adaf_95d659/README.md) | BATT0 JST_2PIN-SMT-RA (unmatched) |
| [B18 · Cell access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/connector/header/adafruit/adaf_95d659/README.md) | [JP4 BATT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B19 · VCC supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_95d659_b19](../../navigation/functional_block/connector/header/adafruit/adaf_95d659_b19/README.md) | [JP1 DCIN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B20 · Load output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_95d659_b20](../../navigation/functional_block/connector/header/adafruit/adaf_95d659_b20/README.md) | [JP3 LOAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B21 · Charge status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_95d659_b21](../../navigation/functional_block/connector/header/adafruit/adaf_95d659_b21/README.md) | [JP2 STATUS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B22 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/connector/jst/adafruit/adaf_95d659/README.md) | LOAD0 JST_2PIN-SMT-RA (unmatched) |
| [B23 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/connector/usb/adafruit/adaf_95d659/README.md) | CN4 USBMINIB (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_95d659](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_95d659/README.md) | [C3 10uF/10V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95d659&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_95d659_b25](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_95d659_b25/README.md) | C4 4700uF/10V (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary source. D2 sits outside the 45 by 38 mm outline at y 51.97. Verify assembly. IC1 separates OUT1 and BATT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 79 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | D2 lands outside the board. Original Eagle terminal groups require a readable source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Cell access | BATT to IC1. GND to IC1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | VCC supply | GND to IC1. VCC to IC1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B20) | Load output | GND to IC1. Net-(IC1-OUT1) to IC1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B21) | Charge status | STAT1/LBO and STAT2 share IC1. Check indicator loads. |
<!-- catalogue-blocks:end -->
